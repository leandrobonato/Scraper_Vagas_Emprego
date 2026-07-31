#!/usr/bin/env python3
"""
Scraper de Vagas de Emprego
----------------------------
Ponto de entrada da aplicação. Busca vagas no LinkedIn e no Indeed para uma
skill informada pelo usuário, aplica filtros de cidade/salário/nível e salva
os resultados em uma planilha Excel.

Uso:
    python main.py --skill "Python" --cidade "São Paulo" --nivel pleno --salario-minimo 5000
"""
import argparse
import sys
from typing import List

from scraper_vagas.config import FiltroBusca, OUTPUT_XLSX, SeleniumConfig
from scraper_vagas.models import Vaga
from scraper_vagas.scrapers.indeed_scraper import IndeedScraper
from scraper_vagas.scrapers.linkedin_scraper import LinkedInScraper
from scraper_vagas.utils.excel_export import salvar_vagas
from scraper_vagas.utils.logger import get_logger

logger = get_logger("main")

SCRAPERS = {
    "linkedin": LinkedInScraper,
    "indeed": IndeedScraper,
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Busca vagas de emprego no LinkedIn e Indeed a partir de uma skill."
    )
    parser.add_argument("--skill", required=True, help="Skill/cargo a ser pesquisado (ex: 'Python', 'Analista de Dados')")
    parser.add_argument("--cidade", default=None, help="Filtrar por cidade (ex: 'São Paulo')")
    parser.add_argument("--salario-minimo", type=float, default=None, help="Salário mínimo desejado")
    parser.add_argument(
        "--nivel", default=None,
        choices=["estagio", "junior", "pleno", "senior", "especialista", "gerente"],
        help="Nível de senioridade da vaga",
    )
    parser.add_argument("--remoto", action="store_true", help="Filtrar apenas vagas remotas")
    parser.add_argument(
        "--fontes", nargs="+", default=["linkedin", "indeed"], choices=list(SCRAPERS.keys()),
        help="Fontes de busca (padrão: linkedin e indeed)",
    )
    parser.add_argument("--paginas", type=int, default=3, help="Número máximo de páginas por fonte (padrão: 3)")
    parser.add_argument("--saida", default=str(OUTPUT_XLSX), help="Caminho do arquivo Excel de saída")
    parser.add_argument("--substituir", action="store_true", help="Substitui a planilha em vez de atualizar/mesclar")
    parser.add_argument("--sem-headless", action="store_true", help="Executa o navegador com interface visível (debug)")
    return parser.parse_args()


def executar_busca(filtro: FiltroBusca, selenium_config: SeleniumConfig) -> List[Vaga]:
    todas_vagas: List[Vaga] = []

    for fonte in filtro.fontes:
        scraper_cls = SCRAPERS[fonte]
        logger.info("Iniciando busca em %s...", fonte)
        try:
            with scraper_cls(selenium_config) as scraper:
                vagas = scraper.buscar_vagas(filtro)
                todas_vagas.extend(vagas)
        except Exception as exc:
            logger.error("Falha ao buscar vagas em %s: %s", fonte, exc, exc_info=True)

    return todas_vagas


def main() -> int:
    args = parse_args()

    try:
        filtro = FiltroBusca(
            skill=args.skill,
            cidade=args.cidade,
            salario_minimo=args.salario_minimo,
            nivel=args.nivel,
            remoto=args.remoto,
            max_paginas=args.paginas,
            fontes=args.fontes,
        )
    except ValueError as exc:
        logger.error("Filtro inválido: %s", exc)
        return 1

    selenium_config = SeleniumConfig(headless=not args.sem_headless)

    logger.info(
        "Buscando vagas | skill='%s' cidade='%s' nível='%s' salário_min=%s remoto=%s fontes=%s",
        filtro.skill, filtro.cidade, filtro.nivel, filtro.salario_minimo, filtro.remoto, filtro.fontes,
    )

    vagas = executar_busca(filtro, selenium_config)

    if not vagas:
        logger.warning("Nenhuma vaga encontrada com os filtros informados.")
        return 0

    from pathlib import Path
    df = salvar_vagas(vagas, Path(args.saida), substituir=args.substituir)

    logger.info("Concluído! %d vagas na planilha final: %s", len(df), args.saida)
    return 0


if __name__ == "__main__":
    sys.exit(main())
