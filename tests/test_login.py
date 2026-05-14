import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Importa o utilitário de preenchimento definido no conftest.py
from conftest import preencher_login

# Seletor do elemento de erro exibido pelo SauceDemo
SELETOR_ERRO = "[data-test='error']"
TIMEOUT = 10  # Tempo máximo de espera em segundos


class TestLogin:
    """Conjunto de testes automatizados para a tela de login do SauceDemo."""

    def test_CT01_login_valido(self, driver):
        """CT-01: Verifica que um usuário válido consegue fazer login com sucesso."""
        preencher_login(driver, "standard_user", "secret_sauce")

        # Aguarda a URL mudar para a página de inventário
        WebDriverWait(driver, TIMEOUT).until(
            EC.url_contains("/inventory.html"),
            message="CT-01 FALHOU: URL não redirecionou para /inventory.html após login válido"
        )

        assert "/inventory.html" in driver.current_url, (
            f"CT-01 FALHOU: URL esperada contém '/inventory.html', mas foi '{driver.current_url}'"
        )

    def test_CT02_usuario_invalido(self, driver):
        """CT-02: Verifica que um usuário inexistente recebe mensagem de erro."""
        preencher_login(driver, "usuario_inexistente", "secret_sauce")

        # Aguarda o elemento de erro aparecer
        elemento_erro = WebDriverWait(driver, TIMEOUT).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, SELETOR_ERRO)),
            message="CT-02 FALHOU: Elemento de erro não apareceu para usuário inválido"
        )

        assert "Username and password do not match" in elemento_erro.text, (
            f"CT-02 FALHOU: Mensagem de erro inesperada: '{elemento_erro.text}'"
        )

    def test_CT03_senha_incorreta(self, driver):
        """CT-03: Verifica que uma senha incorreta exibe mensagem de erro."""
        preencher_login(driver, "standard_user", "senha_errada")

        elemento_erro = WebDriverWait(driver, TIMEOUT).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, SELETOR_ERRO)),
            message="CT-03 FALHOU: Elemento de erro não apareceu para senha incorreta"
        )

        assert "Username and password do not match" in elemento_erro.text, (
            f"CT-03 FALHOU: Mensagem de erro inesperada: '{elemento_erro.text}'"
        )

    def test_CT04a_campo_usuario_vazio(self, driver):
        """CT-04a: Verifica que deixar o usuário vazio exibe mensagem de campo obrigatório."""
        preencher_login(driver, "", "secret_sauce")

        elemento_erro = WebDriverWait(driver, TIMEOUT).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, SELETOR_ERRO)),
            message="CT-04a FALHOU: Elemento de erro não apareceu com campo usuário vazio"
        )

        assert "Username is required" in elemento_erro.text, (
            f"CT-04a FALHOU: Mensagem esperada 'Username is required', obtida: '{elemento_erro.text}'"
        )

    def test_CT04b_campo_senha_vazia(self, driver):
        """CT-04b: Verifica que deixar a senha vazia exibe mensagem de campo obrigatório."""
        preencher_login(driver, "standard_user", "")

        elemento_erro = WebDriverWait(driver, TIMEOUT).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, SELETOR_ERRO)),
            message="CT-04b FALHOU: Elemento de erro não apareceu com campo senha vazio"
        )

        assert "Password is required" in elemento_erro.text, (
            f"CT-04b FALHOU: Mensagem esperada 'Password is required', obtida: '{elemento_erro.text}'"
        )

    def test_CT04c_ambos_campos_vazios(self, driver):
        """CT-04c: Verifica que ambos os campos vazios exibe mensagem de usuário obrigatório."""
        preencher_login(driver, "", "")

        elemento_erro = WebDriverWait(driver, TIMEOUT).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, SELETOR_ERRO)),
            message="CT-04c FALHOU: Elemento de erro não apareceu com ambos os campos vazios"
        )

        assert "Username is required" in elemento_erro.text, (
            f"CT-04c FALHOU: Mensagem esperada 'Username is required', obtida: '{elemento_erro.text}'"
        )

    def test_CT05a_entrada_so_letras(self, driver):
        """CT-05a: Verifica que credenciais válidas compostas só de letras resultam em login bem-sucedido."""
        preencher_login(driver, "standard_user", "secret_sauce")

        WebDriverWait(driver, TIMEOUT).until(
            EC.url_contains("/inventory.html"),
            message="CT-05a FALHOU: Login com apenas letras não redirecionou para /inventory.html"
        )

        assert "/inventory.html" in driver.current_url, (
            f"CT-05a FALHOU: URL inesperada após login com apenas letras: '{driver.current_url}'"
        )

    def test_CT05b_entrada_so_numeros(self, driver):
        """CT-05b: Verifica que credenciais numéricas são processadas sem travar o sistema."""
        preencher_login(driver, "123456789", "87654321")

        # Sistema deve responder — seja com erro, seja redirecionando
        elemento_erro = WebDriverWait(driver, TIMEOUT).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, SELETOR_ERRO)),
            message="CT-05b FALHOU: Sistema travou ou não exibiu resposta para entrada numérica"
        )

        assert elemento_erro.is_displayed(), (
            "CT-05b FALHOU: Erro esperado para credenciais numéricas inválidas não foi exibido"
        )

    def test_CT05c_entrada_caracteres_especiais(self, driver):
        """CT-05c: Verifica que caracteres especiais são processados sem travar o sistema."""
        preencher_login(driver, "!@#$%^&*()", "!@#$%^&*()")

        elemento_erro = WebDriverWait(driver, TIMEOUT).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, SELETOR_ERRO)),
            message="CT-05c FALHOU: Sistema travou ou não exibiu resposta para caracteres especiais"
        )

        assert elemento_erro.is_displayed(), (
            "CT-05c FALHOU: Erro esperado para caracteres especiais não foi exibido"
        )

    def test_CT06a_usuario_1_caractere(self, driver):
        """CT-06a: Verifica que um usuário de apenas 1 caractere resulta em erro."""
        preencher_login(driver, "a", "secret_sauce")

        elemento_erro = WebDriverWait(driver, TIMEOUT).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, SELETOR_ERRO)),
            message="CT-06a FALHOU: Elemento de erro não apareceu para usuário de 1 caractere"
        )

        assert elemento_erro.is_displayed(), (
            "CT-06a FALHOU: Erro esperado para usuário de 1 caractere não foi exibido"
        )

    def test_CT06b_usuario_255_caracteres(self, driver):
        """CT-06b: Verifica que o sistema não trava com usuário de 255 caracteres."""
        usuario_longo = "a" * 255
        preencher_login(driver, usuario_longo, "secret_sauce")

        # Aceita tanto erro quanto sucesso — o sistema não pode travar
        WebDriverWait(driver, TIMEOUT).until(
            EC.any_of(
                EC.url_contains("inventory"),
                EC.visibility_of_element_located((By.CSS_SELECTOR, SELETOR_ERRO))
            ),
            message="CT-06b FALHOU: Sistema não respondeu para usuário de 255 caracteres"
        )

        # Verifica que a página ainda está responsiva
        assert driver.title != "", (
            "CT-06b FALHOU: Página ficou sem título — possível travamento do sistema"
        )

    def test_CT06c_senha_1_caractere(self, driver):
        """CT-06c: Verifica que uma senha de 1 caractere resulta em erro de autenticação."""
        preencher_login(driver, "standard_user", "a")

        elemento_erro = WebDriverWait(driver, TIMEOUT).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, SELETOR_ERRO)),
            message="CT-06c FALHOU: Elemento de erro não apareceu para senha de 1 caractere"
        )

        assert elemento_erro.is_displayed(), (
            "CT-06c FALHOU: Erro esperado para senha de 1 caractere não foi exibido"
        )

    def test_CT07_usuario_bloqueado(self, driver):
        """CT-07: Verifica que usuário bloqueado recebe mensagem informando que está bloqueado."""
        preencher_login(driver, "locked_out_user", "secret_sauce")

        elemento_erro = WebDriverWait(driver, TIMEOUT).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, SELETOR_ERRO)),
            message="CT-07 FALHOU: Elemento de erro não apareceu para usuário bloqueado"
        )

        assert "locked out" in elemento_erro.text.lower(), (
            f"CT-07 FALHOU: Mensagem esperada contém 'locked out', obtida: '{elemento_erro.text}'"
        )
