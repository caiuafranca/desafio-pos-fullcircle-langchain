from __future__ import annotations

from langchain_postgres import PGVector

from config import Settings
from providers import get_embeddings


def build_vector_store(settings: Settings) -> PGVector:
    embeddings = get_embeddings(settings)
    return PGVector(
        embeddings=embeddings,
        collection_name=settings.vector_collection,
        connection=settings.vector_db_connection,
        use_jsonb=True,
    )
