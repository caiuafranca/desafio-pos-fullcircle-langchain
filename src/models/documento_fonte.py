from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import Enum


class StatusIngestao(str, Enum):
    PENDENTE = "pendente"
    PROCESSANDO = "processando"
    CONCLUIDO = "concluido"
    FALHA = "falha"


@dataclass(frozen=True)
class DocumentoFonte:
    nome_arquivo: str
    processado_em: datetime
    status_ingestao: StatusIngestao
    total_trechos: int = 0
