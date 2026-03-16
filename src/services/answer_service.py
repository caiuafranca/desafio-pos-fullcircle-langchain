from __future__ import annotations

from langchain_core.messages import HumanMessage, SystemMessage

from config import Settings
from models.resposta_assistida import RespostaAssistida, TipoResposta
from prompt_builder import (
    build_system_prompt,
    build_user_prompt,
    fallback_message,
    has_explicit_evidence,
)
from providers import get_chat_model
from services.retrieval_service import RetrievalService


class AnswerService:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.retrieval = RetrievalService(settings)
        self.chat_model = get_chat_model(settings)

    def answer(self, question: str) -> RespostaAssistida:
        query = question.strip()
        if not query:
            return RespostaAssistida(texto="Pergunta vazia. Informe uma pergunta valida.", tipo=TipoResposta.FALLBACK)

        docs = self.retrieval.retrieve(query)
        if not docs:
            return RespostaAssistida(texto=fallback_message(), tipo=TipoResposta.FALLBACK)

        if not has_explicit_evidence(query, docs):
            return RespostaAssistida(texto=fallback_message(), tipo=TipoResposta.FALLBACK)

        messages = [
            SystemMessage(content=build_system_prompt()),
            HumanMessage(content=build_user_prompt(query, docs)),
        ]
        llm_response = self.chat_model.invoke(messages).content.strip()
        if not llm_response or fallback_message() in llm_response:
            return RespostaAssistida(texto=fallback_message(), tipo=TipoResposta.FALLBACK)

        evidence_ids = [doc.metadata.get("chunk_id", "sem-id") for doc in docs]
        return RespostaAssistida(
            texto=llm_response,
            tipo=TipoResposta.CONTEXTUAL,
            evidencias=evidence_ids,
        )
