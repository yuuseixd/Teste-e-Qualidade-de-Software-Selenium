# Documentação de Casos de Teste

**Projeto:** Testes Automatizados — SauceDemo  
**Ferramenta:** Selenium + Python + Pytest  
**Site testado:** https://www.saucedemo.com  
**Data:** 14/05/2026

---

## 1. Cenários de Teste — Login

| ID | Cenário | Pré-condição | Dados de Entrada | Resultado Esperado | Status |
|----|---------|--------------|------------------|--------------------|--------|
| CT-01 | Login com credenciais válidas | Site acessível, usuário ativo | Usuário: `standard_user` / Senha: `secret_sauce` | Redirecionamento para `/inventory.html` | ✅ Automatizado |
| CT-02 | Login com usuário inexistente | Site acessível | Usuário: `usuario_inexistente` / Senha: `secret_sauce` | Mensagem: "Username and password do not match" | ✅ Automatizado |
| CT-03 | Login com senha incorreta | Site acessível | Usuário: `standard_user` / Senha: `senha_errada` | Mensagem: "Username and password do not match" | ✅ Automatizado |
| CT-04a | Campo usuário vazio | Site acessível | Usuário: *(vazio)* / Senha: `secret_sauce` | Mensagem: "Username is required" | ✅ Automatizado |
| CT-04b | Campo senha vazio | Site acessível | Usuário: `standard_user` / Senha: *(vazio)* | Mensagem: "Password is required" | ✅ Automatizado |
| CT-04c | Ambos os campos vazios | Site acessível | Usuário: *(vazio)* / Senha: *(vazio)* | Mensagem: "Username is required" | ✅ Automatizado |
| CT-05a | Entrada somente com letras | Site acessível | Usuário: `standard_user` / Senha: `secret_sauce` | Login bem-sucedido (apenas letras aceitas) | ✅ Automatizado |
| CT-05b | Entrada somente com números | Site acessível | Usuário: `123456789` / Senha: `87654321` | Erro exibido (sistema não trava) | ✅ Automatizado |
| CT-05c | Entrada com caracteres especiais | Site acessível | Usuário: `!@#$%^&*()` / Senha: `!@#$%^&*()` | Erro exibido (sistema não trava) | ✅ Automatizado |
| CT-06a | Usuário com 1 caractere | Site acessível | Usuário: `a` / Senha: `secret_sauce` | Erro exibido (usuário inválido/muito curto) | ✅ Automatizado |
| CT-06b | Usuário com 255 caracteres | Site acessível | Usuário: `"a" * 255` / Senha: `secret_sauce` | Sistema responde sem travar | ✅ Automatizado |
| CT-06c | Senha com 1 caractere | Site acessível | Usuário: `standard_user` / Senha: `a` | Erro exibido (senha incorreta) | ✅ Automatizado |
| CT-07 | Login com usuário bloqueado | Site acessível, usuário bloqueado no sistema | Usuário: `locked_out_user` / Senha: `secret_sauce` | Mensagem contém "locked out" | ✅ Automatizado |

---

## 2. Cenários de Teste — Cadastro (Simulado)

> **Observação:** O SauceDemo não possui tela de cadastro real. Os testes abaixo validam as regras de negócio de um formulário hipotético usando funções Python puras, sem necessidade de navegador.

| ID | Cenário | Dados de Entrada | Resultado Esperado | Status |
|----|---------|------------------|--------------------|--------|
| CC-01 | Dados válidos completos | Nome: `João` / Email: `joao@email.com` / Senha: `Senha123` / Confirm.: `Senha123` | `valido=True`, "Cadastro realizado com sucesso" | ✅ Automatizado |
| CC-02 | Senha e confirmação diferentes | Nome: `Ana` / Email: `ana@email.com` / Senha: `123456` / Confirm.: `654321` | `valido=False`, "Senhas não conferem" | ✅ Automatizado |
| CC-03 | E-mail sem "@" | Nome: `Pedro` / Email: `emailinvalido.com` / Senha: `Senha123` / Confirm.: `Senha123` | `valido=False`, "E-mail inválido" | ✅ Automatizado |
| CC-04 | Nome vazio | Nome: *(vazio)* / Email: `user@email.com` / Senha: `Senha123` / Confirm.: `Senha123` | `valido=False`, "Nome é obrigatório" | ✅ Automatizado |
| CC-05 | Senha muito curta (< 6 chars) | Nome: `Maria` / Email: `maria@email.com` / Senha: `123` / Confirm.: `123` | `valido=False`, "Senha deve ter no mínimo 6 caracteres" | ✅ Automatizado |
| CC-06 | Todos os campos vazios | Nome: *(vazio)* / Email: *(vazio)* / Senha: *(vazio)* / Confirm.: *(vazio)* | `valido=False`, "Nome é obrigatório" | ✅ Automatizado |
| CC-07 | E-mail com "@" no início | Nome: `Carlos` / Email: `@email.com` / Senha: `Senha123` / Confirm.: `Senha123` | `valido=True` (borda: "@" está presente) | ✅ Automatizado |
| CC-08 | Senha com caracteres especiais | Nome: `Lucia` / Email: `lucia@email.com` / Senha: `@#$%!&` / Confirm.: `@#$%!&` | `valido=True` (aceita especiais se >= 6 chars) | ✅ Automatizado |

---

## 3. Aprendizados e Observações

### O que é teste automatizado e por que usar

Teste automatizado é a execução de casos de teste por meio de scripts e ferramentas, sem intervenção manual. Em vez de um testador clicar manualmente em cada tela, o código reproduz as ações do usuário e verifica os resultados automaticamente.

**Por que usar:**
- **Velocidade:** centenas de testes em segundos vs. horas de testes manuais
- **Repetibilidade:** mesmo teste executado com precisão em cada build
- **Cobertura:** fácil testar cenários de borda que seriam tediosos manualmente
- **Regressão:** detecta quando uma mudança quebra funcionalidades existentes
- **Documentação viva:** o código de teste descreve o comportamento esperado do sistema

---

### Diferença entre cenário de teste e caso de teste

| Conceito | Definição | Exemplo neste projeto |
|----------|-----------|----------------------|
| **Cenário de teste** | Situação geral que se deseja validar | "Usuário tenta logar com credenciais inválidas" |
| **Caso de teste** | Especificação detalhada com entradas, passos e resultado esperado | CT-02: usuário=`usuario_inexistente`, senha=`secret_sauce` → "Username and password do not match" |

Um cenário pode originar vários casos de teste (ex.: o cenário "campos obrigatórios" gerou CT-04a, CT-04b e CT-04c).

---

### Como o Selenium interage com o navegador

O Selenium WebDriver funciona como uma ponte entre o script Python e o navegador:

1. **Script Python** chama métodos Selenium (ex.: `driver.find_element`, `element.click`)
2. **WebDriver** traduz essas chamadas em comandos do protocolo WebDriver (JSON sobre HTTP)
3. **ChromeDriver** recebe os comandos e os repassa ao Chrome via DevTools Protocol
4. **Chrome** executa a ação real (clicar, digitar, navegar)
5. O resultado retorna pelo mesmo caminho até o script Python

```
Script Python → Selenium → ChromeDriver → Google Chrome
                                          ↕ DOM / JavaScript
```

O `webdriver-manager` automatiza o download e a instalação da versão correta do ChromeDriver, eliminando a necessidade de configuração manual.

---

### Boas práticas aplicadas no projeto

| Prática | Onde aplicada | Benefício |
|---------|---------------|-----------|
| **Fixtures (`conftest.py`)** | Inicialização e encerramento do driver | Evita repetição de código; garante limpeza após cada teste |
| **WebDriverWait** | Todos os testes de login | Elimina `time.sleep()`; espera apenas o necessário |
| **Asserts descritivos** | Todos os testes | Facilita diagnóstico de falhas |
| **`preencher_login` utilitário** | Todos os testes de login | DRY (Don't Repeat Yourself) |
| **`@pytest.mark.parametrize`** | Testes de cadastro | Testa múltiplos cenários com uma única função |
| **Modo headless** | `conftest.py` | Executa sem interface gráfica (CI/CD, servidores) |
| **Separação de responsabilidades** | `tests/` vs `conftest.py` | Testes focados em cenários; infraestrutura no conftest |

---

### Limitações encontradas

1. **SauceDemo não possui tela de cadastro real:** os testes de cadastro (CC-01 a CC-08) simulam validação de formulário via função Python pura, sem interação com o navegador. Em um projeto real, os testes seriam executados contra uma tela de cadastro real.

2. **Usuários fixos:** o SauceDemo usa uma lista fixa de usuários pré-cadastrados. Não é possível criar ou excluir usuários durante os testes.

3. **Ambiente de demonstração:** o site pode ter comportamentos levemente diferentes de um sistema de produção real (ex.: validações simplificadas no lado do servidor).

4. **CT-06b (usuário 255 chars):** o resultado pode variar dependendo de como o navegador lida com campos longos. O teste aceita tanto erro quanto sucesso — o critério é que o sistema não trave.

---

### Sugestões de melhorias futuras

1. **Page Object Model (POM):** encapsular interações com cada página em classes separadas, tornando o código mais modular e fácil de manter.

2. **Testes de API:** complementar os testes de UI com testes diretos na API (se disponível), que são mais rápidos e estáveis.

3. **Integração com CI/CD:** configurar GitHub Actions ou Jenkins para executar os testes automaticamente a cada pull request.

4. **Captura de screenshots em falhas:** adicionar um hook no conftest para salvar screenshot quando um teste falha, facilitando o diagnóstico.

5. **Relatórios avançados:** integrar com Allure Report para relatórios mais ricos com gráficos e histórico de execuções.

6. **Testes de acessibilidade:** usar ferramentas como axe-core para validar conformidade com WCAG junto aos testes Selenium.

7. **Testes em múltiplos navegadores:** expandir para Firefox e Edge usando o mesmo conjunto de testes com fixtures parametrizadas.
