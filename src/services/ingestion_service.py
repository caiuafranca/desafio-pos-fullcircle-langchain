from __future__ import annotations

from datetime import datetime
from pathlib import Path

from config import Settings
from models.documento_fonte import DocumentoFonte, StatusIngestao
from models.trecho_conhecimento import TrechoConhecimento
from pdf_pipeline import load_pdf, split_documents
from vector_store import build_vector_store


class IngestionService:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.vector_store = build_vector_store(settings)

    def ingest(self, pdf_path: str | None = None) -> tuple[DocumentoFonte, list[TrechoConhecimento]]:
        final_pdf_path = pdf_path or self.settings.pdf_path
        docs = load_pdf(final_pdf_path)
        chunks = split_documents(docs, self.settings)

        ids = [chunk.metadata["chunk_id"] for chunk in chunks]
        self.vector_store.add_documents(documents=chunks, ids=ids)

        trechos = [
            TrechoConhecimento(
                chunk_id=chunk.metadata["chunk_id"],
                conteudo=chunk.page_content,
                documento_origem=chunk.metadata.get("source", final_pdf_path),
                pagina=chunk.metadata.get("page"),
                chunk_index=chunk.metadata.get("chunk_index", idx),
                metadados=dict(chunk.metadata),
            )
            for idx, chunk in enumerate(chunks)
        ]

        documento = DocumentoFonte(
            nome_arquivo=Path(final_pdf_path).name,
            processado_em=datetime.utcnow(),
            status_ingestao=StatusIngestao.CONCLUIDO,
            total_trechos=len(trechos),
        )
        return documento, trechos
