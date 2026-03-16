from __future__ import annotations

import argparse
import sys

from config import load_settings
from logging_utils import configure_logging, format_operational_error
from services.answer_service import AnswerService


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Busca semantica em base vetorial.")
    parser.add_argument("question", help="Pergunta para consulta contextual.")
    return parser.parse_args()


def main() -> int:
    configure_logging()
    args = parse_args()
    question = args.question.strip()
    if not question:
        print("Pergunta vazia. Uso: python src/search.py \"<pergunta>\"")
        return 1

    try:
        settings = load_settings()
        service = AnswerService(settings)
        answer = service.answer(question)
        print(answer.texto)
        if answer.evidencias:
            print(f"Evidencias: {', '.join(answer.evidencias)}")
        return 0
    except Exception as err:
        print(format_operational_error("consulta", err))
        return 1


if __name__ == "__main__":
    sys.exit(main())
