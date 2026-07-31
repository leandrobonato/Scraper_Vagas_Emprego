"""Configuração centralizada de logging para o projeto."""
import logging
import sys
from datetime import datetime

from scraper_vagas.config import LOG_DIR


def get_logger(nome: str) -> logging.Logger:
    """Cria (ou reutiliza) um logger configurado com saída em arquivo e console."""
    logger = logging.getLogger(nome)

    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)
    formato = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s", "%Y-%m-%d %H:%M:%S"
    )

    arquivo_log = LOG_DIR / f"scraper_{datetime.now().strftime('%Y%m%d')}.log"
    file_handler = logging.FileHandler(arquivo_log, encoding="utf-8")
    file_handler.setFormatter(formato)

    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formato)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger
