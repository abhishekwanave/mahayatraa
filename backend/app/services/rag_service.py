"""ChromaDB + SentenceTransformers RAG knowledge service with graceful TF-IDF fallback."""

import json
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
        """Load knowledge_documents.json and initialize ChromaDB or TF-IDF fallback."""
        kb_path = settings.DATA_DIR / "rag_knowledge" / "knowledge_documents.json"
        if not kb_path.exists():
            self.docs = []
            self.mode = "empty"
            return {"mode": self.mode, "count": 0}

        with open(kb_path, "r", encoding="utf-8") as f:
            self.docs = json.load(f)

        # Always build fast TF-IDF index as reliable fallback
        corpus = [f"{d['title']} {d['content']} {' '.join(d.get('tags', []))}" for d in self.docs]
        self._vectorizer = TfidfVectorizer(stop_words="english", max_features=5000)
        self._tfidf_matrix = self._vectorizer.fit_transform(corpus)

        # Try ChromaDB + SentenceTransformer (use local cache first to avoid offline hang)
        try:
            import os
            import chromadb
            from chromadb.utils import embedding_functions

            os.environ.setdefault("HF_HUB_OFFLINE", "1")
            os.environ.setdefault("TRANSFORMERS_OFFLINE", "1")
            ef = embedding_functions.SentenceTransformerEmbeddingFunction(
                model_name="all-MiniLM-L6-v2"
            )
            client = chromadb.PersistentClient(path=str(settings.CHROMA_DIR))
            collection = client.get_or_create_collection(
                name="mahayatra_knowledge",
                embedding_function=ef,
            )
            if collection.count() != len(self.docs):
                # Re-index cleanly
                existing_ids = collection.get()["ids"]
                if existing_ids:
                    collection.delete(ids=existing_ids)
                collection.add(
                    ids=[d["id"] for d in self.docs],
                    documents=[d["content"] for d in self.docs],
                    metadatas=[
                        {
                            "destination_id": d["destination_id"],
                            "title": d["title"],
                            "category": d["category"],
                        }
                        for d in self.docs
                    ],
                )
            self._chroma_collection = collection
            self.mode = "chromadb_sentence_transformers"
        except Exception as exc:
            logger.warning("ChromaDB/SentenceTransformer unavailable, using TF-IDF fallback: %s", exc)
            self._chroma_collection = None
            self.mode = "tfidf_fallback"

        return {"mode": self.mode, "count": len(self.docs)}

    def query(self, query_text: str, top_k: int = 5) -> dict[str, Any]:
        """Retrieve top_k relevant destination knowledge documents."""
        if self.mode == "uninitialized":
            self.initialize()

        if not self.docs:
            return {"mode": self.mode, "results": []}

        if self._chroma_collection is not None:
            try:
                res = self._chroma_collection.query(query_texts=[query_text], n_results=min(top_k, len(self.docs)))
                results = []
                ids = res.get("ids", [[]])[0]
                docs = res.get("documents", [[]])[0]
                metas = res.get("metadatas", [[]])[0]
                dists = res.get("distances", [[]])[0]
                for idx, doc_id in enumerate(ids):
                    meta = metas[idx] if idx < len(metas) else {}
                    dist = float(dists[idx]) if idx < len(dists) else 1.0
                    results.append(
                        {
                            "id": doc_id,
                            "destination_id": meta.get("destination_id", ""),
                            "title": meta.get("title", ""),
                            "category": meta.get("category", ""),
                            "snippet": (docs[idx][:320] + "...") if len(docs[idx]) > 320 else docs[idx],
                            "score": round(max(0.0, 1.0 - dist / 2.0), 4),
                        }
                    )
                return {"mode": self.mode, "results": results}
            except Exception as exc:
                logger.warning("ChromaDB query failed, falling back to TF-IDF: %s", exc)

        # TF-IDF fallback
        if self._vectorizer is not None and self._tfidf_matrix is not None:
            q_vec = self._vectorizer.transform([query_text])
            sims = cosine_similarity(q_vec, self._tfidf_matrix).flatten()
            top_indices = sims.argsort()[::-1][:top_k]
            results = []
            for idx in top_indices:
                score = float(sims[idx])
                if score <= 0.0:
                    continue
                d = self.docs[idx]
                results.append(
                    {
                        "id": d["id"],
                        "destination_id": d["destination_id"],
                        "title": d["title"],
                        "category": d["category"],
                        "snippet": (d["content"][:320] + "...") if len(d["content"]) > 320 else d["content"],
                        "score": round(score, 4),
                    }
                )
            return {"mode": "tfidf_fallback", "results": results}

        return {"mode": self.mode, "results": []}


knowledge_service = KnowledgeService()
