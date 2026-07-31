import pytest

from scraper_vagas.utils.filtros import (
    extrair_salario_numerico,
    identificar_nivel,
    nivel_atende_filtro,
    salario_atende_filtro,
)


@pytest.mark.parametrize(
    "texto, esperado",
    [
        ("R$ 5.000,00 - R$ 7.000,00", 5000.0),
        ("R$ 3.500", 3500.0),
        ("Não informado", None),
        ("", None),
        ("Até R$ 10.000 mensais", 10000.0),
    ],
)
def test_extrair_salario_numerico(texto, esperado):
    assert extrair_salario_numerico(texto) == esperado


@pytest.mark.parametrize(
    "texto, esperado",
    [
        ("Desenvolvedor Python Sênior", "senior"),
        ("Analista de Dados Júnior", "junior"),
        ("Estágio em TI", "estagio"),
        ("Desenvolvedor Pleno", "pleno"),
        ("Gerente de Projetos", "gerente"),
        ("Desenvolvedor Full Stack", "Não informado"),
    ],
)
def test_identificar_nivel(texto, esperado):
    assert identificar_nivel(texto) == esperado


def test_salario_atende_filtro_sem_minimo():
    assert salario_atende_filtro("R$ 1.000", None) is True


def test_salario_atende_filtro_acima_do_minimo():
    assert salario_atende_filtro("R$ 8.000", 5000) is True


def test_salario_atende_filtro_abaixo_do_minimo():
    assert salario_atende_filtro("R$ 3.000", 5000) is False


def test_salario_atende_filtro_nao_informado_passa():
    assert salario_atende_filtro("Não informado", 5000) is True


def test_nivel_atende_filtro_sem_filtro():
    assert nivel_atende_filtro("Qualquer coisa", None) is True


def test_nivel_atende_filtro_correspondente():
    assert nivel_atende_filtro("Desenvolvedor Python Sênior", "senior") is True


def test_nivel_atende_filtro_nao_correspondente():
    assert nivel_atende_filtro("Desenvolvedor Python Júnior", "senior") is False
