
"""ChromaDB + SentenceTransformers RAG knowledge service with graceful TF-IDF fallback."""

import json
import os
import logging
from typing import Any

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from app.config import settings

logger = logging.getLogger(__name__)


class KnowledgeService:
    """Hybrid semantic knowledge retriever backed by ChromaDB and TF-IDF fallback."""

    def __init__(self) -> None:
        self.docs: list[dict[str, Any]] = []
        self.mode: str = "uninitialized"
        self._chroma_collection = None
        self._vectorizer: TfidfVectorizer | None = None
        self._tfidf_matrix = None

    def initialize(self) -> dict[str, Any]:
        """Load knowledge documents and initialize ChromaDB or TF-IDF."""

        kb_path = settings.DATA_DIR / "rag_knowledge" / "knowledge_documents.json"

        if not kb_path.exists():
            self.docs = []
            self.mode = "empty"
            logger.warning("Knowledge dataset not found: %s", kb_path)
            return {"mode": self.mode, "count": 0}

        with open(kb_path, "r", encoding="utf-8") as file:
            self.docs = json.load(file)

        if not self.docs:
            self.mode = "empty"
            return {"mode": self.mode, "count": 0}

        # Lightweight mode for memory-limited hosting such as Render Free.
        # TF-IDF remains active; local ChromaDB behavior is unchanged by default.
        lightweight_mode = os.getenv(
            "MAHAYATRA_LIGHTWEIGHT_RAG", ""
        ).strip().lower() in {"1", "true", "yes", "on"}

        if lightweight_mode:
            self.mode = "tfidf_fallback"
            logger.info("Lightweight RAG enabled: using TF-IDF.")
            return {
                "mode": self.mode,
                "count": len(self.docs),
            }

        # Build TF-IDF first so a fallback is always available.
        corpus = [
            f"{doc['title']} {doc['content']} {' '.join(doc.get('tags', []))}"
            for doc in self.docs
        ]

        self._vectorizer = TfidfVectorizer(
            stop_words="english",
            max_features=5000,
        )
        self._tfidf_matrix = self._vectorizer.fit_transform(corpus)

        # Initialize ChromaDB and Sentence Transformers.
        # A fresh hosted server can download the embedding model when needed.
        try:
            import chromadb
            from chromadb.utils import embedding_functions

            embedding_function = (
                embedding_functions.SentenceTransformerEmbeddingFunction(
                    model_name="all-MiniLM-L6-v2"
                )
            )

            settings.CHROMA_DIR.mkdir(parents=True, exist_ok=True)

            client = chromadb.PersistentClient(
                path=str(settings.CHROMA_DIR)
            )

            collection = client.get_or_create_collection(
                name="mahayatra_knowledge",
                embedding_function=embedding_function,
            )

            expected_ids = [doc["id"] for doc in self.docs]
            existing_ids = collection.get()["ids"]

            # Re-index if document IDs or document count have changed.
            if (
                collection.count() != len(self.docs)
                or set(existing_ids) != set(expected_ids)
            ):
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
            self.mode = "chromadb_sentence_transformers"

            logger.info(
                "ChromaDB initialized with %s documents.",
                len(self.docs),
            )

        except Exception:
            logger.exception(
                "ChromaDB/SentenceTransformer unavailable. "
                "Using TF-IDF fallback."
            )
            self._chroma_collection = None
            self.mode = "tfidf_fallback"

        return {
            "mode": self.mode,
            "count": len(self.docs),
        }

    def query(self, query_text: str, top_k: int = 5) -> dict[str, Any]:
        """Retrieve the most relevant destination knowledge documents."""

        if self.mode == "uninitialized":
            self.initialize()

        if not self.docs:
            return {
                "mode": self.mode,
                "results": [],
            }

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
                    metadata = (
                        metadatas[index]
                        if index < len(metadatas)
                        else {}
                    )

                    distance = (
                        float(distances[index])
                        if index < len(distances)
                        else 1.0
                    )

                    document = documents[index]

                    results.append(
                        {
                            "id": doc_id,
                            "destination_id": metadata.get(
                                "destination_id", ""
                            ),
                            "title": metadata.get("title", ""),
                            "category": metadata.get("category", ""),
                            "snippet": (
                                document[:320] + "..."
                                if len(document) > 320
                                else document
                            ),
                            "score": round(
                                max(0.0, 1.0 - distance / 2.0),
                                4,
                            ),
                        }
                    )

                return {
                    "mode": self.mode,
                    "results": results,
                }

            except Exception:
                logger.exception(
                    "ChromaDB query failed. Switching to TF-IDF fallback."
                )

        # TF-IDF fallback.
        if (
            self._vectorizer is not None
            and self._tfidf_matrix is not None
        ):
            query_vector = self._vectorizer.transform([query_text])

            similarities = cosine_similarity(
                query_vector,
                self._tfidf_matrix,
            ).flatten()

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
                        "snippet": (
                            content[:320] + "..."
                            if len(content) > 320
                            else content
                        ),
                        "score": round(score, 4),
                    }
                )

            return {
                "mode": "tfidf_fallback",
                "results": results,
            }

        return {
            "mode": self.mode,
            "results": [],
        }


knowledge_service = KnowledgeService()
