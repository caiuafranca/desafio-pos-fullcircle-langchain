from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum


class TipoResposta(str, Enum):
    CONTEXTUAL = "contextual"
    FALLBACK = "fallback"


@dataclass(frozen=True)
class RespostaAssistida:
    texto: str
    tipo: TipoResposta
    evidencias: list[str] = field(default_factory=list)
    respondido_em: datetime = field(default_factory=datetime.utcnow)
