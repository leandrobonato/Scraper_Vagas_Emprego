from pathlib import Path

import pandas as pd

from scraper_vagas.models import Vaga
from scraper_vagas.utils.excel_export import salvar_vagas


def _vaga(link: str, titulo: str = "Vaga Teste") -> Vaga:
    return Vaga(
        titulo=titulo,
        empresa="Empresa Teste",
        cidade="Remoto",
        fonte="LinkedIn",
        link=link,
        salario="R$ 5.000",
        nivel="pleno",
    )


def test_salvar_vagas_cria_arquivo(tmp_path: Path):
    caminho = tmp_path / "vagas.xlsx"
    vagas = [_vaga("https://exemplo.com/1"), _vaga("https://exemplo.com/2")]

    df = salvar_vagas(vagas, caminho)

    assert caminho.exists()
    assert len(df) == 2


def test_salvar_vagas_remove_duplicatas(tmp_path: Path):
    caminho = tmp_path / "vagas.xlsx"
    vagas_iniciais = [_vaga("https://exemplo.com/1")]
    salvar_vagas(vagas_iniciais, caminho)

    vagas_novas = [_vaga("https://exemplo.com/1", titulo="Vaga Atualizada"), _vaga("https://exemplo.com/2")]
    df_final = salvar_vagas(vagas_novas, caminho)

    assert len(df_final) == 2
    assert "Vaga Atualizada" in df_final["Título"].values


def test_salvar_vagas_substituir(tmp_path: Path):
    caminho = tmp_path / "vagas.xlsx"
    salvar_vagas([_vaga("https://exemplo.com/1")], caminho)
    df_final = salvar_vagas([_vaga("https://exemplo.com/2")], caminho, substituir=True)

    assert len(df_final) == 1
    assert df_final.iloc[0]["Link"] == "https://exemplo.com/2"
