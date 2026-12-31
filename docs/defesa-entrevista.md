# Defesa do projeto em entrevista

Material para explicar este projeto com as próprias palavras, sem decorar texto.

## Pitch de 30 segundos

"Eu especializei o DIO Agent como mentor de cibersegurança. Em vez de responder direto, ele segue uma skill de análise de vulnerabilidades: confirma que o alvo é laboratório próprio, pergunta o contexto antes de qualquer comando, classifica a falha em CWE, OWASP e MITRE ATT&CK, mede impacto, probabilidade e severidade numa matriz, orienta a correção da causa raiz e exige teste de regressão como prova. Validei com um laboratório de SQL Injection antes e depois, com 10 testes passando, e com dois cenários de infraestrutura no mesmo formato de ficha de risco, para os casos serem comparáveis. Nenhum modelo foi treinado: a especialização está escrita em Markdown, em persona, conhecimento e skill."

## Perguntas prováveis

**Por que contexto antes de comando?**
Porque a mesma falha muda de severidade conforme exposição e dados. SSH aberto num laboratório isolado é exercício; o mesmo SSH em produção com dado pessoal é incidente esperando acontecer. Sem contexto, qualquer severidade é chute e qualquer comando pode ser a prioridade errada.

**O que é causa raiz aqui, com exemplo?**
No login, o sintoma é aceitar entrada sem senha válida. A causa raiz é montar SQL juntando texto do usuário, sem separar comando de dado. Bloquear a palavra OR trataria o sintoma e a falha voltaria por outro caminho; consulta parametrizada fecha a causa.

**Como você sabe que a correção funcionou?**
Teste de regressão reproduzível: os três bypass que exploravam a versão vulnerável são recusados na corrigida, e o login legítimo continua funcionando. São 10 testes em unittest, só com biblioteca padrão e dados sintéticos. Correção sem prova é opinião.

**Por que mapear para MITRE ATT&CK?**
CWE nomeia o defeito, OWASP situa o risco na aplicação e o ATT&CK mostra como um atacante usaria a falha numa campanha — no SQL Injection, T1190 para acesso inicial e T1078 como consequência. Isso conecta a correção de código com a visão de defesa e de detecção.

**Qual foi a melhoria que você escolheu e por quê?**
Análise sempre no mesmo formato, a ficha de risco, com validação por teste. Com três casos no mesmo formato — código, servidor exposto e nuvem pública — dá para comparar, priorizar e acompanhar o que falta validar, que é o que um time de segurança faz com uma fila de achados.

**Quais são os limites do projeto?**
A skill é um roteiro em Markdown: ela orienta o agente, não executa varredura sozinha nem substitui ferramenta de análise estática ou teste de invasão autorizado. A severidade usa matriz qualitativa simples, adequada para estudo; num ambiente real, ela conviveria com CVSS, contexto de negócio e apetite a risco da organização.

**O que você faria a seguir?**
Levar a revisão para o fluxo de desenvolvimento, no espírito DevSecOps: rodar a suíte de regressão a cada alteração e usar a ficha de risco como registro de revisão antes de produção. Depois, uma skill de testes de segurança e outra de trilha de estudos, que são as sugestões da Expert.
