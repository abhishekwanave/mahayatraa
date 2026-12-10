"""ChromaDB + SentenceTransformers RAG knowledge service with chunked collection and TF-IDF fallback."""

import json
import os
import logging
from typing import Any

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from app.config import settings
from app.services.document_chunking_service import DocumentChunk, chunk_knowledge_documents

logger = logging.getLogger(__name__)


class KnowledgeService:
    """Hybrid semantic knowledge retriever backed by ChromaDB (doc + chunked collections) and TF-IDF fallback."""

    def __init__(self) -> None:
        self.docs: list[dict[str, Any]] = []
        self.chunks: list[DocumentChunk] = []
        self.mode: str = "uninitialized"
        self._chroma_collection = None
        self._chunk_collection = None
        self._vectorizer: TfidfVectorizer | None = None
        self._tfidf_matrix = None
        self._chunk_vectorizer: TfidfVectorizer | None = None
        self._chunk_tfidf_matrix = None

    def initialize(self) -> dict[str, Any]:
        """Load knowledge documents, build chunks, and initialize ChromaDB + TF-IDF."""
        kb_path = settings.DATA_DIR / "rag_knowledge" / "knowledge_documents.json"

        if not kb_path.exists():
            self.docs = []
            self.chunks = []
            self.mode = "empty"
            logger.warning("Knowledge dataset not found: %s", kb_path)
            return {"mode": self.mode, "count": 0, "chunk_count": 0}

        with open(kb_path, "r", encoding="utf-8") as file:
            self.docs = json.load(file)

        if not self.docs:
            self.chunks = []
            self.mode = "empty"
            return {"mode": self.mode, "count": 0, "chunk_count": 0}

        self.chunks = chunk_knowledge_documents(self.docs, target_tokens=800, overlap_tokens=120)

        # Build TF-IDF matrices first so a fallback is always available (including in lightweight mode).
        corpus = [
            f"{doc['title']} {doc['content']} {' '.join(doc.get('tags', []))}"
            for doc in self.docs
        ]
        self._vectorizer = TfidfVectorizer(stop_words="english", max_features=5000)
        self._tfidf_matrix = self._vectorizer.fit_transform(corpus)

        if self.chunks:
            chunk_corpus = [
                f"{c.title} {c.category} {' '.join(c.tags)} {c.content}"
                for c in self.chunks
            ]
            self._chunk_vectorizer = TfidfVectorizer(stop_words="english", max_features=6000)
            self._chunk_tfidf_matrix = self._chunk_vectorizer.fit_transform(chunk_corpus)

        lightweight_mode = os.getenv("MAHAYATRA_LIGHTWEIGHT_RAG", "").strip().lower() in {
            "1",
            "true",
            "yes",
            "on",
        }
        if lightweight_mode:
            self.mode = "tfidf_fallback"
            logger.info("Lightweight RAG enabled: using TF-IDF (%s docs, %s chunks).", len(self.docs), len(self.chunks))
            return {
                "mode": self.mode,
                "count": len(self.docs),
                "chunk_count": len(self.chunks),
            }

        try:
            import chromadb
            from chromadb.utils import embedding_functions

            embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
                model_name="all-MiniLM-L6-v2"
            )
            settings.CHROMA_DIR.mkdir(parents=True, exist_ok=True)
            client = chromadb.PersistentClient(path=str(settings.CHROMA_DIR))

            # 1. Existing flat document collection (preserved for /api/knowledge/search compatibility)
            collection = client.get_or_create_collection(
                name="mahayatra_knowledge",
                embedding_function=embedding_function,
            )
            expected_ids = [doc["id"] for doc in self.docs]
            existing_ids = collection.get()["ids"]
            if collection.count() != len(self.docs) or set(existing_ids) != set(expected_ids):
                if existing_ids:
                    collection.delete(ids=existing_ids)
                collection.add(
                    ids=expected_ids,
                    documents=[doc["content"] for doc in self.docs],
                    metadatas=[
                        {
                            "destination_id": doc["destination_id"],
                            "title": doc["title"],
                            "category": doc["category"],
                        }
                        for doc in self.docs
                    ],
                )
            self._chroma_collection = collection

            # 2. Chunked collection with rich metadata
            chunk_collection = client.get_or_create_collection(
                name="mahayatra_knowledge_chunks",
                embedding_function=embedding_function,
            )
            expected_chunk_ids = [c.chunk_id for c in self.chunks]
            existing_chunk_ids = chunk_collection.get()["ids"]
            if chunk_collection.count() != len(self.chunks) or set(existing_chunk_ids) != set(expected_chunk_ids):
                if existing_chunk_ids:
                    chunk_collection.delete(ids=existing_chunk_ids)
                if self.chunks:
                    chunk_collection.add(
                        ids=expected_chunk_ids,
                        documents=[c.content for c in self.chunks],
                        metadatas=[
                            {
                                "doc_id": c.doc_id,
                                "destination_id": c.destination_id,
                                "title": c.title,
                                "category": c.category,
                                "chunk_index": c.chunk_index,
                                "total_chunks": c.total_chunks,
                                "source": c.source,
                            }
                            for c in self.chunks
                        ],
                    )
            self._chunk_collection = chunk_collection
            self.mode = "chromadb_sentence_transformers"
            logger.info("ChromaDB initialized with %s docs and %s chunks.", len(self.docs), len(self.chunks))
        except Exception:
            logger.exception("ChromaDB/SentenceTransformer unavailable. Using TF-IDF fallback.")
            self._chroma_collection = None
            self._chunk_collection = None
            self.mode = "tfidf_fallback"

        return {
            "mode": self.mode,
            "count": len(self.docs),
            "chunk_count": len(self.chunks),
        }

    def query(self, query_text: str, top_k: int = 5) -> dict[str, Any]:
        """Retrieve the most relevant destination knowledge documents."""
        if self.mode == "uninitialized":
            self.initialize()

        if not self.docs:
            return {"mode": self.mode, "results": []}

        if self._chroma_collection is not None:
            try:
                result = self._chroma_collection.query(
                    query_texts=[query_text],
                    n_results=min(top_k, len(self.docs)),
                )
                results = []
                ids = result.get("ids", [[]])[0]
                documents = result.get("documents", [[]])[0]
                metadatas = result.get("metadatas", [[]])[0]
                distances = result.get("distances", [[]])[0]

                for index, doc_id in enumerate(ids):
                    metadata = metadatas[index] if index < len(metadatas) else {}
                    distance = float(distances[index]) if index < len(distances) else 1.0
                    document = documents[index]
                    results.append(
                        {
                            "id": doc_id,
                            "destination_id": metadata.get("destination_id", ""),
                            "title": metadata.get("title", ""),
                            "category": metadata.get("category", ""),
                            "snippet": document[:320] + "..." if len(document) > 320 else document,
                            "score": round(max(0.0, 1.0 - distance / 2.0), 4),
                        }
                    )
                return {"mode": self.mode, "results": results}
            except Exception:
                logger.exception("ChromaDB query failed. Switching to TF-IDF fallback.")

        if self._vectorizer is not None and self._tfidf_matrix is not None:
            query_vector = self._vectorizer.transform([query_text])
            similarities = cosine_similarity(query_vector, self._tfidf_matrix).flatten()
            top_indices = similarities.argsort()[::-1][:top_k]
            results = []
            for index in top_indices:
                score = float(similarities[index])
                if score <= 0.0:
                    continue
                document = self.docs[index]
                content = document["content"]
                results.append(
                    {
                        "id": document["id"],
                        "destination_id": document["destination_id"],
                        "title": document["title"],
                        "category": document["category"],
                        "snippet": content[:320] + "..." if len(content) > 320 else content,
                        "score": round(score, 4),
                    }
                )
            return {"mode": "tfidf_fallback", "results": results}

        return {"mode": self.mode, "results": []}

    def query_chunks(
        self,
        query_text: str,
        top_k: int = 5,
        category: str | None = None,
        destination_id: str | None = None,
    ) -> dict[str, Any]:
        """Retrieve relevant knowledge chunks with optional metadata filtering."""
        if self.mode == "uninitialized":
            self.initialize()

        if not self.chunks:
            return {"mode": self.mode, "results": []}

        where_filter: dict[str, Any] | None = None
        conditions: list[dict[str, Any]] = []
        if category:
            conditions.append({"category": category})
        if destination_id:
            conditions.append({"destination_id": destination_id})
        if len(conditions) == 1:
            where_filter = conditions[0]
        elif len(conditions) > 1:
            where_filter = {"$and": conditions}

        if self._chunk_collection is not None:
            try:
                query_kwargs: dict[str, Any] = {
                    "query_texts": [query_text],
                    "n_results": min(top_k, len(self.chunks)),
                }
                if where_filter:
                    query_kwargs["where"] = where_filter

                result = self._chunk_collection.query(**query_kwargs)
                ids = result.get("ids", [[]])[0]
                documents = result.get("documents", [[]])[0]
                metadatas = result.get("metadatas", [[]])[0]
                distances = result.get("distances", [[]])[0]

                results = []
                for idx, chunk_id in enumerate(ids):
                    meta = metadatas[idx] if idx < len(metadatas) else {}
                    distance = float(distances[idx]) if idx < len(distances) else 1.0
                    doc_text = documents[idx]
                    results.append(
                        {
                            "chunk_id": chunk_id,
                            "doc_id": meta.get("doc_id", ""),
                            "destination_id": meta.get("destination_id", ""),
                            "title": meta.get("title", ""),
                            "category": meta.get("category", ""),
                            "chunk_index": meta.get("chunk_index", 0),
                            "total_chunks": meta.get("total_chunks", 1),
                            "source": meta.get("source", ""),
                            "content": doc_text,
                            "snippet": doc_text[:320] + "..." if len(doc_text) > 320 else doc_text,
                            "score": round(max(0.0, 1.0 - distance / 2.0), 4),
                        }
                    )
                return {"mode": self.mode, "results": results}
            except Exception:
                logger.exception("ChromaDB chunk query failed. Falling back to TF-IDF.")

        if self._chunk_vectorizer is not None and self._chunk_tfidf_matrix is not None:
            query_vector = self._chunk_vectorizer.transform([query_text])
            similarities = cosine_similarity(query_vector, self._chunk_tfidf_matrix).flatten()
            ranked_indices = similarities.argsort()[::-1]

            results = []
            for idx in ranked_indices:
                score = float(similarities[idx])
                if score <= 0.0:
                    break
                ch = self.chunks[idx]
                if category and ch.category.lower() != category.lower():
                    continue
                if destination_id and ch.destination_id != destination_id:
                    continue
                results.append(
                    {
                        "chunk_id": ch.chunk_id,
                        "doc_id": ch.doc_id,
                        "destination_id": ch.destination_id,
                        "title": ch.title,
                        "category": ch.category,
                        "chunk_index": ch.chunk_index,
                        "total_chunks": ch.total_chunks,
                        "source": ch.source,
                        "content": ch.content,
                        "snippet": ch.content[:320] + "..." if len(ch.content) > 320 else ch.content,
                        "score": round(score, 4),
                    }
                )
                if len(results) >= top_k:
                    break
            return {"mode": "tfidf_fallback", "results": results}

        return {"mode": self.mode, "results": []}


knowledge_service = KnowledgeService()
