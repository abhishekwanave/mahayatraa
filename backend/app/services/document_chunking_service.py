"""Document chunking service for MahaYatra RAG knowledge base."""

from dataclasses import dataclass
import re
from typing import Any


@dataclass(frozen=True)
class DocumentChunk:
    chunk_id: str
    doc_id: str
    destination_id: str
    title: str
    category: str
    chunk_index: int
    total_chunks: int
    source: str
    tags: list[str]
    content: str


def _estimate_tokens(text: str) -> int:
    """Approximate token count (~1.3 tokens per whitespace word)."""
    words = text.split()
    return int(len(words) * 1.3)


def chunk_text(
    text: str,
    target_tokens: int = 800,
    overlap_tokens: int = 120,
) -> list[str]:
    """Split text into overlapping chunks while preserving paragraph boundaries where possible."""
    cleaned = text.strip()
    if not cleaned:
        return []

    if _estimate_tokens(cleaned) <= target_tokens:
        return [cleaned]

    # Split on paragraphs or sentence boundaries
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n+", cleaned) if p.strip()]
    if len(paragraphs) == 1:
        paragraphs = [s.strip() for s in re.split(r"(?<=[.!?])\s+", cleaned) if s.strip()]

    target_words = max(80, int(target_tokens / 1.3))
    overlap_words = max(15, int(overlap_tokens / 1.3))

    chunks: list[str] = []
    current_words: list[str] = []

    for para in paragraphs:
        para_words = para.split()
        if len(current_words) + len(para_words) <= target_words:
            current_words.extend(para_words)
            continue

        if current_words:
            chunks.append(" ".join(current_words))
            overlap_slice = current_words[-overlap_words:] if overlap_words > 0 else []
            current_words = list(overlap_slice)

        # Handle single paragraph larger than target_words
        if len(para_words) > target_words:
            start = 0
            while start < len(para_words):
                end = min(len(para_words), start + target_words)
                segment = para_words[start:end]
                if current_words and start == 0:
                    combined = current_words + segment
                    chunks.append(" ".join(combined[:target_words]))
                    current_words = combined[max(0, target_words - overlap_words) : target_words]
                else:
                    chunks.append(" ".join(segment))
                if end == len(para_words):
                    break
                start = max(start + 1, end - overlap_words)
            current_words = []
        else:
            current_words.extend(para_words)

    if current_words:
        chunks.append(" ".join(current_words))

    return chunks


def chunk_knowledge_documents(
    docs: list[dict[str, Any]],
    target_tokens: int = 800,
    overlap_tokens: int = 120,
) -> list[DocumentChunk]:
    """Convert raw knowledge documents into metadata-rich DocumentChunk objects."""
    all_chunks: list[DocumentChunk] = []

    for doc in docs:
        doc_id = str(doc.get("id", ""))
        dest_id = str(doc.get("destination_id", ""))
        title = str(doc.get("title", "")).strip()
        category = str(doc.get("category", "")).strip()
        tags = [str(t) for t in doc.get("tags", [])]
        source = str(doc.get("source", "MahaYatra Verified Knowledge Base"))
        raw_content = str(doc.get("content", "")).strip()

        text_parts = chunk_text(raw_content, target_tokens=target_tokens, overlap_tokens=overlap_tokens)
        if not text_parts:
            continue

        total = len(text_parts)
        for idx, part in enumerate(text_parts):
            header = f"{title} ({category})" if title else category
            enriched = f"{header}\n{part}" if header and not part.startswith(title) else part
            all_chunks.append(
                DocumentChunk(
                    chunk_id=f"{doc_id}__chunk_{idx}",
                    doc_id=doc_id,
                    destination_id=dest_id,
                    title=title,
                    category=category,
                    chunk_index=idx,
                    total_chunks=total,
                    source=source,
                    tags=tags,
                    content=enriched,
                )
            )

    return all_chunks
