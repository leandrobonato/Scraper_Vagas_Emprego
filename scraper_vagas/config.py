"""Configurações gerais do Scraper de Vagas de Emprego."""
import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
LOG_DIR = BASE_DIR / "logs"

DATA_DIR.mkdir(exist_ok=True)
LOG_DIR.mkdir(exist_ok=True)

NIVEIS_VALIDOS = ["estagio", "junior", "pleno", "senior", "especialista", "gerente"]


@dataclass
class FiltroBusca:
    """Filtros aplicados na busca de vagas."""

    skill: str
    cidade: Optional[str] = None
    salario_minimo: Optional[float] = None
    nivel: Optional[str] = None
    remoto: bool = False
    max_paginas: int = 3
    fontes: list = field(default_factory=lambda: ["linkedin", "indeed"])

    def __post_init__(self):
        if self.nivel:
            nivel_normalizado = self.nivel.strip().lower()
            if nivel_normalizado not in NIVEIS_VALIDOS:
                raise ValueError(
                    f"Nível inválido: '{self.nivel}'. Opções: {', '.join(NIVEIS_VALIDOS)}"
                )
            self.nivel = nivel_normalizado


@dataclass
class SeleniumConfig:
    """Configurações do WebDriver Selenium."""

    headless: bool = True
    timeout: int = 15
    tempo_espera_min: float = 1.5
    tempo_espera_max: float = 3.5
    user_agent: str = (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36"
    )


OUTPUT_XLSX = DATA_DIR / "vagas_emprego.xlsx"
