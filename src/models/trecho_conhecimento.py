from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class TrechoConhecimento:
    chunk_id: str
    conteudo: str
    documento_origem: str
    pagina: int | None
    chunk_index: int
    metadados: dict[str, Any] = field(default_factory=dict)
