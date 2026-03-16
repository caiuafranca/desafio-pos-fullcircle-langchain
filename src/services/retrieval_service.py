from __future__ import annotations

from langchain_core.documents import Document

from config import Settings
from vector_store import build_vector_store


class RetrievalService:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.vector_store = build_vector_store(settings)

    def retrieve(self, question: str) -> list[Document]:
        query = question.strip()
        if not query:
            return []
        try:
            docs = self.vector_store.similarity_search(query=query, k=self.settings.top_k)
        except Exception:
            return []
        return docs
