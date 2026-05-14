import pytest


def validar_cadastro(nome, email, senha, confirmacao_senha):
    """
    Valida os dados de um formulário de cadastro com regras de negócio.
    Retorna um dicionário com 'valido' (bool) e 'mensagem' (str).
    """
    # Regra 1: Nome não pode ser vazio
    if not nome:
        return {"valido": False, "mensagem": "Nome é obrigatório"}

    # Regra 2: Email deve conter o caractere "@"
    if "@" not in email:
        return {"valido": False, "mensagem": "E-mail inválido"}

    # Regra 3: Senha deve ter no mínimo 6 caracteres
    if len(senha) < 6:
        return {"valido": False, "mensagem": "Senha deve ter no mínimo 6 caracteres"}

    # Regra 4: Senha e confirmação devem ser idênticas
    if senha != confirmacao_senha:
        return {"valido": False, "mensagem": "Senhas não conferem"}

    # Tudo válido
    return {"valido": True, "mensagem": "Cadastro realizado com sucesso"}


class TestCadastro:
    """
    Testes simulados para um formulário de cadastro.
    O SauceDemo não possui tela de cadastro real, por isso os testes
    validam a lógica de negócio usando funções Python puras,
    sem necessidade de abrir o navegador.
    """

    @pytest.mark.parametrize("nome, email, senha, confirmacao, esperado_valido, esperada_mensagem", [
        # CC-01: Dados completamente válidos
        (
            "João", "joao@email.com", "Senha123", "Senha123",
            True, "Cadastro realizado com sucesso"
        ),
        # CC-02: Senha e confirmação diferentes
        (
            "Ana", "ana@email.com", "123456", "654321",
            False, "Senhas não conferem"
        ),
        # CC-03: E-mail sem "@"
        (
            "Pedro", "emailinvalido.com", "Senha123", "Senha123",
            False, "E-mail inválido"
        ),
        # CC-04: Nome vazio
        (
            "", "user@email.com", "Senha123", "Senha123",
            False, "Nome é obrigatório"
        ),
        # CC-05: Senha muito curta (menos de 6 caracteres)
        (
            "Maria", "maria@email.com", "123", "123",
            False, "Senha deve ter no mínimo 6 caracteres"
        ),
        # CC-06: Todos os campos vazios — primeira regra disparada é nome
        (
            "", "", "", "",
            False, "Nome é obrigatório"
        ),
        # CC-07: E-mail com "@" no início — borda válida pois "@" está presente
        (
            "Carlos", "@email.com", "Senha123", "Senha123",
            True, "Cadastro realizado com sucesso"
        ),
        # CC-08: Senha com caracteres especiais (>= 6 chars) — deve ser aceita
        (
            "Lucia", "lucia@email.com", "@#$%!&", "@#$%!&",
            True, "Cadastro realizado com sucesso"
        ),
    ])
    def test_validar_cadastro(
        self, nome, email, senha, confirmacao, esperado_valido, esperada_mensagem
    ):
        """Valida as regras de negócio do formulário de cadastro com dados parametrizados."""
        resultado = validar_cadastro(nome, email, senha, confirmacao)

        assert resultado["valido"] == esperado_valido, (
            f"FALHOU: Para nome='{nome}', email='{email}', senha='{senha}' | "
            f"'valido' esperado: {esperado_valido}, obtido: {resultado['valido']}"
        )

        assert resultado["mensagem"] == esperada_mensagem, (
            f"FALHOU: Para nome='{nome}', email='{email}', senha='{senha}' | "
            f"Mensagem esperada: '{esperada_mensagem}', obtida: '{resultado['mensagem']}'"
        )
