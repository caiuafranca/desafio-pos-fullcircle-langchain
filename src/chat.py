from __future__ import annotations

import sys

from config import load_settings
from logging_utils import configure_logging, format_operational_error
from services.answer_service import AnswerService


EXIT_COMMANDS = {"sair", "exit", "quit"}


def main() -> int:
    configure_logging()
    print("Chat iniciado. Digite sua pergunta. Para sair, use: sair, exit ou quit.")

    try:
        settings = load_settings()
        service = AnswerService(settings)
    except Exception as err:
        print(format_operational_error("inicializacao", err))
        return 1

    while True:
        try:
            question = input("> ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nSessao encerrada.")
            return 0

        if question.lower() in EXIT_COMMANDS:
            print("Sessao encerrada.")
            return 0

        if not question:
            print("Pergunta vazia. Digite uma pergunta valida.")
            continue

        try:
            answer = service.answer(question)
            print(answer.texto)
            if answer.evidencias:
                print(f"Evidencias: {', '.join(answer.evidencias)}")
        except Exception as err:
            print(format_operational_error("consulta no chat", err))


if __name__ == "__main__":
    sys.exit(main())
