from __future__ import annotations

from pathlib import Path
from typing import List

from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from config import Settings


def load_pdf(path: str) -> List[Document]:
    pdf_path = Path(path)
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF nao encontrado: {pdf_path}")
    loader = PyPDFLoader(str(pdf_path))
    return loader.load()


def split_documents(documents: list[Document], settings: Settings) -> List[Document]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=settings.chunk_size,
        chunk_overlap=settings.chunk_overlap,
    )
    chunks = splitter.split_documents(documents)
    source = settings.pdf_path
    enriched: List[Document] = []
    for index, doc in enumerate(chunks):
        metadata = dict(doc.metadata)
        metadata["chunk_index"] = index
        metadata["chunk_id"] = f"{Path(source).stem}-chunk-{index:06d}"
        metadata["source"] = metadata.get("source", source)
        enriched.append(Document(page_content=doc.page_content, metadata=metadata))
    return enriched
