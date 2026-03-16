from __future__ import annotations

from langchain_core.embeddings import Embeddings
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_openai import ChatOpenAI, OpenAIEmbeddings

from config import Settings


def get_embeddings(settings: Settings) -> Embeddings:
    provider = settings.embedding_provider.lower()
    if provider == "openai":
        return OpenAIEmbeddings(model=settings.embedding_model)
    raise ValueError(f"Provedor de embeddings nao suportado: {settings.embedding_provider}")


def get_chat_model(settings: Settings) -> BaseChatModel:
    provider = settings.llm_provider.lower()
    if provider == "openai":
        return ChatOpenAI(model=settings.llm_model, temperature=0)
    raise ValueError(f"Provedor de LLM nao suportado: {settings.llm_provider}")
