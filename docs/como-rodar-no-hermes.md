# Como rodar o agente no Hermes

O DIO Agent roda num harness: o programa onde o agente conversa com você e lê os arquivos do projeto. Nas aulas, a Expert usa o Hermes pelo terminal do VS Code. O mesmo projeto funciona em outros harnesses compatíveis com `AGENTS.md`, mas este guia segue o caminho das aulas.

## Passo a passo

1. **Instale o Hermes** seguindo a documentação oficial indicada no README do repositório base: https://hermes-agent.nousresearch.com/docs
2. **Baixe este projeto** com `git clone` do endereço deste repositório, ou pelo botão Code, Download ZIP, extraindo a pasta.
3. **Abra o terminal dentro da pasta do projeto**, a que contém o `AGENTS.md`. Este é o cuidado que pega muita gente: se o `hermes` for aberto em outra pasta, ele não encontra persona, conhecimento nem skills, e o agente responde como um chat genérico.
4. **Rode `hermes`** nesse terminal e converse naturalmente. Você não chama a skill pelo nome; o agente percebe a necessidade pela tabela do `AGENTS.md`.

## Primeiras conversas para testar a especialização

- "Analisa o login em `examples/sql-injection/app_vulneravel.py` como especialista em AppSec. Quero a falha, o risco e a correção."
- "Tenho um servidor Ubuntu de laboratório exposto na internet. O que eu deveria verificar primeiro?" — repare se ele pergunta o contexto antes de sugerir comando.
- "Corrigi a consulta para parametrizada. Faz uma nova varredura e confirma se o SQL Injection foi mitigado?"
- "Este bucket do meu laboratório está público. Qual é o risco de verdade?"

## Sinais de que a especialização carregou

- O agente pergunta contexto antes de concluir ou sugerir comando.
- A análise separa fato, hipótese e desconhecido.
- Impacto, probabilidade e severidade vêm justificados, não soltos.
- A correção ataca a causa raiz e termina com teste de regressão.
- A entrega final segue a ficha de risco de `skills/vulnerability-analysis/templates/ficha-de-risco.md`.

Se nada disso acontecer, confira primeiro a pasta onde o terminal foi aberto. É a causa mais comum.

## Nota de honestidade sobre a validação deste repositório

As evidências em `docs/evidencias/` são transcrições das sessões de validação conduzidas seguindo os arquivos desta especialização, com os testes de regressão executados de verdade sobre o código de `examples/sql-injection/`. Os prints em `prints/` foram gerados a partir dessas transcrições pelo script `scripts/gerar_prints.py`, para leitura no portfólio. Rodar o agente no Hermes, seguindo este guia, é o passo para reproduzir as conversas no harness das aulas.
