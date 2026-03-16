from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime


@dataclass(frozen=True)
class ConsultaUsuario:
    pergunta: str
    consultado_em: datetime = field(default_factory=datetime.utcnow)
