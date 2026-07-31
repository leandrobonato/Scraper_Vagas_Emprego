"""Classe base abstrata para os scrapers de vagas de emprego."""
from abc import ABC, abstractmethod
from typing import List

from selenium import webdriver

from scraper_vagas.config import FiltroBusca, SeleniumConfig
from scraper_vagas.models import Vaga
from scraper_vagas.utils.browser import criar_driver
from scraper_vagas.utils.logger import get_logger


class BaseScraper(ABC):
    """Interface comum que todo scraper de vagas deve implementar."""

    nome_fonte: str = "base"

    def __init__(self, selenium_config: SeleniumConfig | None = None):
        self.selenium_config = selenium_config or SeleniumConfig()
        self.logger = get_logger(self.__class__.__name__)
        self.driver: webdriver.Chrome | None = None

    def __enter__(self):
        self.driver = criar_driver(self.selenium_config)
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.driver:
            self.driver.quit()
            self.logger.info("WebDriver encerrado.")

    @abstractmethod
    def buscar_vagas(self, filtro: FiltroBusca) -> List[Vaga]:
        """Executa a busca de vagas de acordo com o filtro informado."""
        raise NotImplementedError
