"""Gerenciamento do WebDriver Selenium (Chrome) usado pelos scrapers."""
import random
import time

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from scraper_vagas.config import SeleniumConfig
from scraper_vagas.utils.logger import get_logger

logger = get_logger(__name__)


def criar_driver(config: SeleniumConfig) -> webdriver.Chrome:
    """Cria uma instância do Chrome WebDriver com as opções configuradas."""
    options = Options()

    if config.headless:
        options.add_argument("--headless=new")

    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument(f"user-agent={config.user_agent}")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    driver.set_page_load_timeout(config.timeout)

    driver.execute_cdp_cmd(
        "Page.addScriptToEvaluateOnNewDocument",
        {"source": "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"},
    )

    logger.info("WebDriver Chrome iniciado (headless=%s)", config.headless)
    return driver


def espera_aleatoria(minimo: float, maximo: float) -> None:
    """Aguarda um tempo aleatório para simular comportamento humano e evitar bloqueios."""
    time.sleep(random.uniform(minimo, maximo))
