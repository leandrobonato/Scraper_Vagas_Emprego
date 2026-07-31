from scraper_vagas.models import Vaga


def test_vaga_to_dict_contem_todas_colunas():
    vaga = Vaga(
        titulo="Desenvolvedor Python",
        empresa="TechCorp",
        cidade="São Paulo",
        fonte="LinkedIn",
        link="https://exemplo.com/vaga/1",
        salario="R$ 6.000",
        nivel="pleno",
    )
    dados = vaga.to_dict()

    assert dados["Título"] == "Desenvolvedor Python"
    assert dados["Empresa"] == "TechCorp"
    assert dados["Fonte"] == "LinkedIn"
    assert dados["Salário"] == "R$ 6.000"
    assert "Coletado em" in dados


def test_vaga_valores_padrao():
    vaga = Vaga(
        titulo="Analista",
        empresa="Empresa X",
        cidade="Remoto",
        fonte="Indeed",
        link="https://exemplo.com/vaga/2",
    )
    assert vaga.salario == "Não informado"
    assert vaga.nivel == "Não informado"
    assert vaga.descricao == ""
