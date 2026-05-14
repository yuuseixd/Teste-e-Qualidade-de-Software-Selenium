import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager


def preencher_login(driver, usuario, senha):
    """Utilitário: preenche os campos de login e clica no botão."""
    campo_usuario = driver.find_element(By.CSS_SELECTOR, "#user-name")
    campo_senha = driver.find_element(By.CSS_SELECTOR, "#password")
    botao_login = driver.find_element(By.CSS_SELECTOR, "#login-button")

    # Limpa os campos antes de preencher
    campo_usuario.clear()
    campo_senha.clear()

    campo_usuario.send_keys(usuario)
    campo_senha.send_keys(senha)
    botao_login.click()


@pytest.fixture(scope="function")
def driver():
    """Fixture que inicializa o Chrome e abre o SauceDemo antes de cada teste."""
    opcoes = Options()
    opcoes.add_argument("--headless")               # Executa sem abrir janela visível
    opcoes.add_argument("--no-sandbox")             # Necessário em ambientes CI/Linux
    opcoes.add_argument("--disable-dev-shm-usage")  # Evita erros de memória compartilhada
    opcoes.add_argument("--window-size=1280,720")   # Define tamanho da janela virtual

    # Instala e configura o ChromeDriver automaticamente via webdriver-manager
    servico = Service(ChromeDriverManager().install())
    navegador = webdriver.Chrome(service=servico, options=opcoes)

    # Abre o site antes de cada teste
    navegador.get("https://www.saucedemo.com")

    yield navegador  # Entrega o driver para o teste

    # Encerra o navegador após cada teste
    navegador.quit()
