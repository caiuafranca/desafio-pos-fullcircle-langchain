from __future__ import annotations

import re
from typing import Iterable

from langchain_core.documents import Document

from config import FALLBACK_MESSAGE


def build_system_prompt() -> str:
    return (
        "Voce responde perguntas apenas com base no contexto fornecido. "
        "Nao use conhecimento externo. "
        f"Se nao houver evidencia explicita no contexto, retorne exatamente: {FALLBACK_MESSAGE}"
    )


def build_user_prompt(question: str, context_docs: Iterable[Document]) -> str:
    context = "\n\n".join(doc.page_content for doc in context_docs)
    return (
        f"Pergunta do usuario:\n{question}\n\n"
        "Contexto permitido:\n"
        f"{context}\n\n"
        "Responda de forma objetiva e estritamente baseada no contexto."
    )


def fallback_message() -> str:
    return FALLBACK_MESSAGE


def _tokenize(text: str) -> set[str]:
    return {token for token in re.findall(r"[a-zA-Z0-9_]+", text.lower()) if len(token) > 2}


def has_explicit_evidence(question: str, context_docs: Iterable[Document]) -> bool:
    question_tokens = _tokenize(question)
    if not question_tokens:
        return False
    context_tokens: set[str] = set()
    for doc in context_docs:
        context_tokens.update(_tokenize(doc.page_content))
    return bool(question_tokens.intersection(context_tokens))
