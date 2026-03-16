from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv


FALLBACK_MESSAGE = "Nao tenho informacoes necessarias para responder sua pergunta."


@dataclass(frozen=True)
class Settings:
    pdf_path: str
    vector_collection: str
    vector_db_host: str
    vector_db_port: int
    vector_db_name: str
    vector_db_user: str
    vector_db_password: str
    embedding_provider: str
    embedding_model: str
    llm_provider: str
    llm_model: str
    chunk_size: int
    chunk_overlap: int
    top_k: int
    fallback_message: str = FALLBACK_MESSAGE

    @property
    def vector_db_connection(self) -> str:
        return (
            "postgresql+psycopg://"
            f"{self.vector_db_user}:{self.vector_db_password}"
            f"@{self.vector_db_host}:{self.vector_db_port}/{self.vector_db_name}"
        )


def _read_int(name: str, default: int) -> int:
    value = os.getenv(name, str(default))
    try:
        return int(value)
    except ValueError as exc:
        raise ValueError(f"Variavel {name} deve ser numero inteiro. Valor recebido: {value}") from exc


def load_settings() -> Settings:
    load_dotenv()
    return Settings(
        pdf_path=os.getenv("PDF_PATH", "pdf/document.pdf"),
        vector_collection=os.getenv("VECTOR_COLLECTION", "pdf_knowledge"),
        vector_db_host=os.getenv("VECTOR_DB_HOST", "localhost"),
        vector_db_port=_read_int("VECTOR_DB_PORT", 5433),
        vector_db_name=os.getenv("VECTOR_DB_NAME", "langchain"),
        vector_db_user=os.getenv("VECTOR_DB_USER", "langchain"),
        vector_db_password=os.getenv("VECTOR_DB_PASSWORD", "langchain"),
        embedding_provider=os.getenv("EMBEDDING_PROVIDER", "openai"),
        embedding_model=os.getenv("EMBEDDING_MODEL", "text-embedding-3-small"),
        llm_provider=os.getenv("LLM_PROVIDER", "openai"),
        llm_model=os.getenv("LLM_MODEL", "gpt-4o-mini"),
        chunk_size=_read_int("CHUNK_SIZE", 1000),
        chunk_overlap=_read_int("CHUNK_OVERLAP", 150),
        top_k=_read_int("TOP_K", 10),
    )
