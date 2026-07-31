"""Funções auxiliares para interpretar e aplicar filtros nas vagas coletadas."""
import re
from typing import Optional

MAPA_NIVEL = {
    "estagio": ["estágio", "estagio", "intern", "trainee"],
    "junior": ["júnior", "junior", "jr"],
    "pleno": ["pleno", "mid-level", "mid level"],
    "senior": ["sênior", "senior", "sr"],
    "especialista": ["especialista", "specialist", "expert"],
    "gerente": ["gerente", "manager", "coordenador", "coordinator", "head"],
}


def extrair_salario_numerico(texto_salario: str) -> Optional[float]:
    """Extrai o menor valor numérico de uma string de salário (ex: 'R$ 5.000 - R$ 7.000')."""
    if not texto_salario:
        return None
    numeros = re.findall(r"[\d\.]+(?:,\d{2})?", texto_salario.replace(" ", ""))
    if not numeros:
        return None
    valores = []
    for numero in numeros:
        limpo = numero.replace(".", "").replace(",", ".")
        try:
            valores.append(float(limpo))
        except ValueError:
            continue
    return min(valores) if valores else None


def identificar_nivel(texto: str) -> str:
    """Identifica o nível de senioridade a partir do título/descrição da vaga."""
    texto_lower = texto.lower()
    for nivel, termos in MAPA_NIVEL.items():
        if any(termo in texto_lower for termo in termos):
            return nivel
    return "Não informado"


def salario_atende_filtro(texto_salario: str, salario_minimo: Optional[float]) -> bool:
    """Verifica se o salário da vaga atende ao mínimo exigido pelo filtro."""
    if salario_minimo is None:
        return True
    valor = extrair_salario_numerico(texto_salario)
    if valor is None:
        return True
    return valor >= salario_minimo


def nivel_atende_filtro(texto: str, nivel_filtro: Optional[str]) -> bool:
    """Verifica se o nível da vaga atende ao filtro solicitado."""
    if not nivel_filtro:
        return True
    return identificar_nivel(texto) == nivel_filtro
