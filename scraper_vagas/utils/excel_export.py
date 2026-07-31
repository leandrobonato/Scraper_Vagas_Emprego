"""Exportação e atualização da planilha de vagas usando Pandas + OpenPyXL."""
from pathlib import Path
from typing import List

import pandas as pd
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo

from scraper_vagas.models import Vaga
from scraper_vagas.utils.logger import get_logger

logger = get_logger(__name__)

COLUNAS = [
    "Título", "Empresa", "Cidade", "Nível", "Salário",
    "Fonte", "Data de Publicação", "Link", "Descrição", "Coletado em",
]


def _carregar_existente(caminho: Path) -> pd.DataFrame:
    if caminho.exists():
        try:
            return pd.read_excel(caminho, sheet_name="Vagas")
        except Exception as exc:
            logger.warning("Não foi possível ler a planilha existente (%s). Criando nova.", exc)
    return pd.DataFrame(columns=COLUNAS)


def salvar_vagas(vagas: List[Vaga], caminho: Path, substituir: bool = False) -> pd.DataFrame:
    """Salva/atualiza a planilha de vagas, removendo duplicatas pelo link."""
    novos = pd.DataFrame([v.to_dict() for v in vagas], columns=COLUNAS)

    if substituir or not caminho.exists():
        df_final = novos
    else:
        existente = _carregar_existente(caminho)
        df_final = pd.concat([existente, novos], ignore_index=True)

    if not df_final.empty:
        df_final.drop_duplicates(subset=["Link"], keep="last", inplace=True)
        df_final.sort_values(by="Coletado em", ascending=False, inplace=True)
        df_final.reset_index(drop=True, inplace=True)

    caminho.parent.mkdir(parents=True, exist_ok=True)

    with pd.ExcelWriter(caminho, engine="openpyxl") as writer:
        df_final.to_excel(writer, sheet_name="Vagas", index=False)

    _formatar_planilha(caminho, df_final)

    logger.info("Planilha salva em %s (%d vagas)", caminho, len(df_final))
    return df_final


def _formatar_planilha(caminho: Path, df: pd.DataFrame) -> None:
    """Aplica formatação: cabeçalho estilizado, largura de colunas, tabela e filtros."""
    from openpyxl import load_workbook

    wb = load_workbook(caminho)
    ws = wb["Vagas"]

    cabecalho_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
    cabecalho_fonte = Font(color="FFFFFF", bold=True)

    for col_idx, coluna in enumerate(df.columns, start=1):
        cell = ws.cell(row=1, column=col_idx)
        cell.fill = cabecalho_fill
        cell.font = cabecalho_fonte
        cell.alignment = Alignment(horizontal="center", vertical="center")

    larguras = {
        "Título": 40, "Empresa": 25, "Cidade": 20, "Nível": 14, "Salário": 18,
        "Fonte": 12, "Data de Publicação": 16, "Link": 45, "Descrição": 60, "Coletado em": 18,
    }
    for col_idx, coluna in enumerate(df.columns, start=1):
        letra = get_column_letter(col_idx)
        ws.column_dimensions[letra].width = larguras.get(coluna, 20)

    ws.freeze_panes = "A2"

    if len(df) > 0:
        n_linhas = len(df) + 1
        n_colunas = len(df.columns)
        ultima_coluna = get_column_letter(n_colunas)
        ref = f"A1:{ultima_coluna}{n_linhas}"

        tabela = Table(displayName="TabelaVagas", ref=ref)
        tabela.tableStyleInfo = TableStyleInfo(
            name="TableStyleMedium9", showRowStripes=True, showFirstColumn=False
        )
        ws.add_table(tabela)

    wb.save(caminho)
