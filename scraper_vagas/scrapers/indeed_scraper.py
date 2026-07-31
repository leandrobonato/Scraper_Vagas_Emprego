"""Scraper de vagas de emprego no Indeed."""
from typing import List
from urllib.parse import quote

from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from scraper_vagas.config import FiltroBusca
from scraper_vagas.models import Vaga
from scraper_vagas.scrapers.base_scraper import BaseScraper
from scraper_vagas.utils.browser import espera_aleatoria
from scraper_vagas.utils.filtros import (
    identificar_nivel,
    nivel_atende_filtro,
    salario_atende_filtro,
)

BASE_URL = "https://www.indeed.com/jobs"


class IndeedScraper(BaseScraper):
    """Coleta vagas do Indeed a partir de uma skill/palavra-chave."""

    nome_fonte = "Indeed"

    def _montar_url(self, filtro: FiltroBusca, pagina: int) -> str:
        params = f"?q={quote(filtro.skill)}"
        if filtro.cidade:
            params += f"&l={quote(filtro.cidade)}"
        if filtro.remoto:
            params += "&remotejob=032b3046-06a3-4876-8dfd-474eb5e7ed11"
        params += f"&start={pagina * 10}"
        return BASE_URL + params

    def buscar_vagas(self, filtro: FiltroBusca) -> List[Vaga]:
        vagas: List[Vaga] = []

        if not self.driver:
            raise RuntimeError("Driver não inicializado. Use 'with IndeedScraper(...) as scraper'.")

        for pagina in range(filtro.max_paginas):
            url = self._montar_url(filtro, pagina)
            self.logger.info("Acessando Indeed (página %d): %s", pagina + 1, url)

            try:
                self.driver.get(url)
                WebDriverWait(self.driver, self.selenium_config.timeout).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, "div.mosaic-provider-jobcards, #mosaic-provider-jobcards"))
                )
            except TimeoutException:
                self.logger.warning("Nenhum resultado carregado na página %d. Encerrando paginação.", pagina + 1)
                break

            espera_aleatoria(self.selenium_config.tempo_espera_min, self.selenium_config.tempo_espera_max)

            cards = self.driver.find_elements(By.CSS_SELECTOR, "div.job_seen_beacon")
            if not cards:
                self.logger.info("Nenhuma vaga encontrada na página %d.", pagina + 1)
                break

            for card in cards:
                vaga = self._extrair_vaga(card)
                if vaga is None:
                    continue

                texto_completo = f"{vaga.titulo} {vaga.descricao}"
                if not nivel_atende_filtro(texto_completo, filtro.nivel):
                    continue
                if not salario_atende_filtro(vaga.salario, filtro.salario_minimo):
                    continue

                vagas.append(vaga)

            espera_aleatoria(self.selenium_config.tempo_espera_min, self.selenium_config.tempo_espera_max)

        self.logger.info("Indeed: %d vagas coletadas após filtros.", len(vagas))
        return vagas

    def _extrair_vaga(self, card) -> Vaga | None:
        try:
            titulo = card.find_element(By.CSS_SELECTOR, "h2.jobTitle span").text.strip()
            link_elemento = card.find_element(By.CSS_SELECTOR, "h2.jobTitle a")
            link = link_elemento.get_attribute("href")
        except NoSuchElementException:
            self.logger.debug("Card de vaga incompleto, ignorando.")
            return None

        try:
            empresa = card.find_element(By.CSS_SELECTOR, "span[data-testid='company-name']").text.strip()
        except NoSuchElementException:
            empresa = "Não informado"

        try:
            cidade = card.find_element(By.CSS_SELECTOR, "div[data-testid='text-location']").text.strip()
        except NoSuchElementException:
            cidade = "Não informado"

        try:
            salario = card.find_element(By.CSS_SELECTOR, "div.metadata.salary-snippet-container").text.strip()
        except NoSuchElementException:
            salario = "Não informado"

        try:
            descricao = card.find_element(By.CSS_SELECTOR, "div.job-snippet").text.strip()
        except NoSuchElementException:
            descricao = ""

        nivel = identificar_nivel(f"{titulo} {descricao}")

        return Vaga(
            titulo=titulo,
            empresa=empresa,
            cidade=cidade,
            fonte=self.nome_fonte,
            link=link,
            salario=salario,
            nivel=nivel,
            descricao=descricao,
        )
