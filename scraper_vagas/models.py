"""Modelos de dados usados pelo scraper."""
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Vaga:
    """Representa uma vaga de emprego coletada de uma fonte."""

    titulo: str
    empresa: str
    cidade: str
    fonte: str
    link: str
    salario: str = "Não informado"
    nivel: str = "Não informado"
    descricao: str = ""
    data_publicacao: str = "Não informado"
    data_coleta: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    def to_dict(self) -> dict:
        return {
            "Título": self.titulo,
            "Empresa": self.empresa,
            "Cidade": self.cidade,
            "Nível": self.nivel,
            "Salário": self.salario,
            "Fonte": self.fonte,
            "Data de Publicação": self.data_publicacao,
            "Link": self.link,
            "Descrição": self.descricao,
            "Coletado em": self.data_coleta,
        }
