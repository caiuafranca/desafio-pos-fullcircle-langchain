from __future__ import annotations

import argparse
import sys

from config import load_settings
from logging_utils import configure_logging, format_operational_error, get_logger
from services.ingestion_service import IngestionService


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Ingestao de PDF para base vetorial.")
    parser.add_argument("--pdf-path", default=None, help="Caminho do PDF para ingestao.")
    return parser.parse_args()


def main() -> int:
    configure_logging()
    logger = get_logger("ingest")
    args = parse_args()

    try:
        settings = load_settings()
        service = IngestionService(settings)
        documento, trechos = service.ingest(pdf_path=args.pdf_path)
        logger.info(
            "Ingestao concluida: arquivo=%s trechos=%d status=%s",
            documento.nome_arquivo,
            len(trechos),
            documento.status_ingestao.value,
        )
        print(f"Ingestao concluida com sucesso. Trechos gravados: {len(trechos)}")
        return 0
    except Exception as err:
        print(format_operational_error("ingestao", err))
        return 1


if __name__ == "__main__":
    sys.exit(main())
