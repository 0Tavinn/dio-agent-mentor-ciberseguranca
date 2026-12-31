# DIO Agent — Mentor de Cibersegurança

Especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) como mentor de cibersegurança: em vez de responder direto, o agente entende o contexto, avalia impacto, probabilidade e severidade, orienta a correção da causa raiz e exige prova de que ela funcionou.

Nenhum modelo é treinado. O agente aprende pelo que está escrito nos arquivos deste repositório — persona, conhecimento e skill, todos em Markdown e em português.

## A especialização, e por quê

Chat genérico pula direto para o comando ou para a lista de boas práticas, sem saber se o ativo é um laboratório isolado ou um servidor de produção com dados pessoais. Em segurança, essa diferença muda tudo: a mesma falha pode ser exercício tranquilo ou incidente grave.

Esta especialização força o caminho profissional, em 8 etapas: confirmar o escopo de laboratório próprio, levantar o contexto antes de concluir, identificar a fraqueza e a causa raiz, classificar sem forçar rótulo, medir o risco com matriz, corrigir a causa, validar com teste de regressão e fechar com ficha de risco padronizada. É o raciocínio de AppSec e de resposta a incidentes, em escala de estudo, e o estudante participa de cada etapa em vez de receber a análise pronta.

## A melhoria escolhida

Das ideias de evolução do desafio, a escolhida foi **a análise sempre no mesmo formato, com impacto, probabilidade e severidade justificados — somada à validação por teste de regressão**. Com três casos no mesmo formato (código, servidor exposto e nuvem pública), dá para comparar, priorizar e acompanhar o que falta validar, como um time de segurança faz com uma fila de achados. A tabela comparativa está em `examples/cenarios/README.md`.

## Arquivos criados ou alterados

| Arquivo | Papel |
|---|---|
| `skills/vulnerability-analysis/SKILL.md` | A skill nova: roteiro em 8 etapas com regras defensivas, que o agente segue |
| `skills/vulnerability-analysis/README.md` | A skill explicada para pessoas: o que faz, como usar, o que não faz |
| `skills/vulnerability-analysis/templates/ficha-de-risco.md` | O formato fixo de entrega de cada análise |
| `skills/vulnerability-analysis/templates/perguntas-de-contexto.md` | As perguntas que o agente faz antes de concluir, e por que cada uma importa |
| `agent/knowledge/security-basics.md` | Conhecimento novo: vulnerabilidade, ameaça, risco, tríade confidencialidade, integridade e disponibilidade, matriz de severidade e boas práticas |
| `agent/knowledge/mitre-attack-appsec.md` | Conhecimento novo: como relacionar CWE, OWASP e MITRE ATT&CK sem forçar classificação |
| `agent/persona.md` | Persona especializada: mentor de cibersegurança, contexto antes de comando, prova acima de opinião |
| `AGENTS.md` | Definição do agente especializado, com a skill nova na tabela de skills e os limites defensivos |
| `examples/sql-injection/` | Laboratório antes e depois: login vulnerável, login corrigido com consulta parametrizada e 10 testes de regressão |
| `examples/cenarios/` | Fichas de risco de servidor Ubuntu exposto e de armazenamento em nuvem público, com tabela comparativa |
| `docs/evidencias/` | Transcrições das sessões de validação: análise, perguntas de contexto, comparação com chat genérico e prova da correção |
| `docs/como-rodar-no-hermes.md` | Passo a passo para rodar no harness das aulas, com os sinais de que a especialização carregou |
| `docs/defesa-entrevista.md` | Pitch e perguntas prováveis para defender o projeto |
| `prints/` | Prints de evidência gerados das transcrições |
| `scripts/gerar_prints.py` | Script que gera os prints a partir das transcrições |
| `scripts/verificar_projeto.py` | Verificação pré-submissão, item a item do checklist do desafio |
| `tests/test_estrutura.py` | Testes de estrutura da especialização |

## Como rodar no harness

Resumo; o passo a passo completo está em `docs/como-rodar-no-hermes.md`.

1. Instale o Hermes pela documentação oficial indicada no README do repositório base.
2. Baixe este projeto com `git clone` ou Download ZIP e extraia a pasta.
3. Abra o terminal **dentro da pasta do projeto**, a que contém o `AGENTS.md`, e rode `hermes`. Aberto em outro lugar, o harness não encontra os arquivos e o agente responde como chat genérico.
4. Converse naturalmente. Experimente: "Tenho um servidor Ubuntu de laboratório exposto na internet. O que eu deveria verificar primeiro?" e repare se ele pergunta o contexto antes de sugerir qualquer comando.

## Evidências

Análise do login vulnerável, com causa raiz, classificação CWE-89 e MITRE ATT&CK T1190, severidade justificada e correção orientada. Transcrição completa em `docs/evidencias/01-analise-app-py.md`.

![Análise do app.py vulnerável](prints/01-analise-sql-injection.png)

As perguntas de contexto diante do servidor Ubuntu exposto: nenhum comando antes de entender ativo, exposição e controles. Transcrição completa em `docs/evidencias/02-perguntas-contexto-ubuntu.md`.

![Perguntas de contexto antes de qualquer comando](prints/02-perguntas-de-contexto.png)

A mesma pergunta num chat genérico e no agente especializado. Análise da diferença em `docs/evidencias/03-comparacao-chat-generico.md`.

![Chat genérico contra agente especializado](prints/03-comparacao-chat-generico.png)

A prova da correção está nos testes, não na opinião: os três bypass que exploravam a versão vulnerável são recusados na corrigida, e o login legítimo continua funcionando.

```bash
cd examples/sql-injection
python3 -m unittest test_sql_injection -v
# Ran 10 tests — OK
```

Transcrição da nova varredura em `docs/evidencias/04-validacao-correcao.md`. Os prints foram gerados das transcrições por `scripts/gerar_prints.py`, para leitura no portfólio; a nota de honestidade sobre a validação está em `docs/como-rodar-no-hermes.md`.

## Estrutura do repositório

```text
dio-agent-mentor-ciberseguranca/
├── README.md
├── AGENTS.md
├── CLAUDE.md
├── agent/
│   ├── persona.md
│   └── knowledge/
│       ├── security-basics.md
│       └── mitre-attack-appsec.md
├── skills/
│   └── vulnerability-analysis/
│       ├── SKILL.md
│       ├── README.md
│       └── templates/
├── examples/
│   ├── sql-injection/
│   └── cenarios/
├── docs/
│   ├── evidencias/
│   ├── como-rodar-no-hermes.md
│   └── defesa-entrevista.md
├── prints/
├── scripts/
└── tests/
```

## Checklist antes de submeter

- A skill nova tem `name` e `description` no `SKILL.md` e aparece na tabela do `AGENTS.md`.
- Os testes usam só código e cenários de laboratório, com dados sintéticos.
- Todo arquivo e toda pasta citados neste README existem e têm conteúdo, conferido por `scripts/verificar_projeto.py`.
- O link enviado é o do repositório, não o de um arquivo dentro dele.
- O repositório está na conta do autor e público.
- O nome do repositório é legível, em minúsculas e sem acento: `dio-agent-mentor-ciberseguranca`.
