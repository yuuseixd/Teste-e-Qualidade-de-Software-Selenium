# Projeto de Testes Automatizados — SauceDemo

Projeto acadêmico de testes automatizados utilizando **Selenium + Python + Pytest** para o site [SauceDemo](https://www.saucedemo.com), um e-commerce de demonstração criado especificamente para prática de automação de testes.

O projeto cobre 13 cenários de teste de login (CT-01 a CT-07) e 8 cenários simulados de cadastro (CC-01 a CC-08).

---

## Pré-requisitos

- **Python 3.8+** instalado ([download](https://www.python.org/downloads/))
- **Google Chrome** instalado (versão mais recente recomendada)
- Conexão com a internet (para acessar o SauceDemo e baixar o ChromeDriver)

---

## Instalação passo a passo

### 1. Clonar ou baixar o projeto

```bash
# Via git
git clone <url-do-repositorio>
cd projeto_testes_login

# Ou descompacte o arquivo ZIP e entre na pasta
cd projeto_testes_login
```

### 2. Criar o ambiente virtual

```bash
python -m venv venv
```

### 3. Ativar o ambiente virtual

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

> Quando ativado, o terminal exibirá `(venv)` antes do prompt.

### 4. Instalar as dependências

```bash
pip install -r requirements.txt
```

---

## Como executar os testes

### Todos os testes (login + cadastro)
```bash
pytest tests/ -v
```

### Apenas testes de login
```bash
pytest tests/test_login.py -v
```

### Apenas testes de cadastro
```bash
pytest tests/test_cadastro.py -v
```

### Com relatório HTML (recomendado)
```bash
pytest tests/ -v --html=reports/relatorio.html --self-contained-html
```

> O relatório será salvo em `reports/relatorio.html`. Abra-o no navegador para visualizar os resultados.

### Executar um teste específico
```bash
pytest tests/test_login.py::TestLogin::test_CT01_login_valido -v
```

---

## Estrutura do projeto

```
projeto_testes_login/
├── tests/
│   ├── __init__.py           # Marca a pasta como pacote Python
│   ├── test_login.py         # 13 casos de teste de login (CT-01 a CT-07)
│   └── test_cadastro.py      # 8 casos de teste de cadastro (CC-01 a CC-08)
├── reports/
│   └── .gitkeep              # Mantém a pasta no controle de versão
├── docs/
│   └── casos_de_teste.md     # Documentação completa dos casos de teste
├── conftest.py               # Fixture do driver + utilitário preencher_login
├── requirements.txt          # Dependências do projeto
└── README.md                 # Este arquivo
```

### Descrição de cada arquivo

| Arquivo | Descrição |
|---------|-----------|
| `conftest.py` | Configuração central do Pytest. Contém a fixture `driver` (inicializa o Chrome em modo headless, abre o SauceDemo, encerra após cada teste) e a função `preencher_login()` |
| `tests/test_login.py` | Testes automatizados da tela de login usando Selenium e WebDriverWait |
| `tests/test_cadastro.py` | Testes simulados de cadastro usando `@pytest.mark.parametrize` e funções Python puras (sem navegador) |
| `requirements.txt` | Lista de dependências Python do projeto |
| `docs/casos_de_teste.md` | Documentação de todos os casos de teste, aprendizados e observações |
| `reports/` | Pasta destinada aos relatórios HTML gerados pelo pytest-html |

---

## Credenciais do SauceDemo

O site disponibiliza os seguintes usuários de teste (todos com a mesma senha):

| Usuário | Senha | Comportamento |
|---------|-------|---------------|
| `standard_user` | `secret_sauce` | Login normal — acesso completo |
| `locked_out_user` | `secret_sauce` | Login bloqueado — exibe mensagem de erro |
| `problem_user` | `secret_sauce` | Login com comportamentos com defeito (imagens quebradas, etc.) |
| `performance_glitch_user` | `secret_sauce` | Login com atraso intencional de performance |
| `error_user` | `secret_sauce` | Login com erros em algumas funcionalidades |
| `visual_user` | `secret_sauce` | Login com defeitos visuais intencionais |

---

## Resultados esperados

### Testes de Login

| ID | Método | Resultado Esperado |
|----|--------|--------------------|
| CT-01 | `test_CT01_login_valido` | PASS — URL contém `/inventory.html` |
| CT-02 | `test_CT02_usuario_invalido` | PASS — Exibe "Username and password do not match" |
| CT-03 | `test_CT03_senha_incorreta` | PASS — Exibe "Username and password do not match" |
| CT-04a | `test_CT04a_campo_usuario_vazio` | PASS — Exibe "Username is required" |
| CT-04b | `test_CT04b_campo_senha_vazia` | PASS — Exibe "Password is required" |
| CT-04c | `test_CT04c_ambos_campos_vazios` | PASS — Exibe "Username is required" |
| CT-05a | `test_CT05a_entrada_so_letras` | PASS — Login bem-sucedido |
| CT-05b | `test_CT05b_entrada_so_numeros` | PASS — Exibe mensagem de erro |
| CT-05c | `test_CT05c_entrada_caracteres_especiais` | PASS — Exibe mensagem de erro |
| CT-06a | `test_CT06a_usuario_1_caractere` | PASS — Exibe mensagem de erro |
| CT-06b | `test_CT06b_usuario_255_caracteres` | PASS — Sistema responde sem travar |
| CT-06c | `test_CT06c_senha_1_caractere` | PASS — Exibe mensagem de erro |
| CT-07 | `test_CT07_usuario_bloqueado` | PASS — Mensagem contém "locked out" |

### Testes de Cadastro

Todos os 8 casos parametrizados (CC-01 a CC-08) devem resultar em **PASS**, validando as regras de negócio da função `validar_cadastro()`.

---

## Tecnologias utilizadas

| Tecnologia | Versão | Uso |
|------------|--------|-----|
| Python | 3.8+ | Linguagem principal |
| Selenium | 4.x | Automação do navegador |
| Pytest | 7.x+ | Framework de testes |
| pytest-html | 3.x+ | Geração de relatórios HTML |
| webdriver-manager | 4.x | Gerenciamento automático do ChromeDriver |

---

## Observações

- Os testes de login rodam em **modo headless** (sem abrir janela do Chrome visível), o que é ideal para ambientes de CI/CD.
- Para ver o Chrome abrir durante os testes (modo visual), remova ou comente a linha `opcoes.add_argument("--headless")` no `conftest.py`.
- Os testes de cadastro **não utilizam o navegador** — validam lógica de negócio via Python puro.
