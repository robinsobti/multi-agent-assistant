"""Pinecone vector store helpers (placeholder implementation)."""

from __future__ import annotations

from typing import Iterable, List

from langchain_core.embeddings import Embeddings
from langchain_pinecone import PineconeVectorStore

from ops.config import get_settings


def get_vector_store(embedding: Embeddings | None = None) -> PineconeVectorStore:
    """Return a Pinecone-backed LangChain vector store."""
    if embedding is None:
        raise ValueError("An embedding function is required to initialize PineconeVectorStore.")
    settings = get_settings()
    if not settings.pinecone_api_key:
        raise ValueError("PINECONE_API_KEY is not configured.")
    return PineconeVectorStore(
        index_name=settings.pinecone_index_name,
        embedding=embedding,
        pinecone_api_key=settings.pinecone_api_key,
    )


def dry_run_ingest(documents: Iterable[str]) -> List[str]:
    """Pretend to index documents; returns ids for logging."""
    return [f"doc-{idx}" for idx, _ in enumerate(documents, start=1)]
