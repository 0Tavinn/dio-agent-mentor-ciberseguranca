# Evidência 01 — Análise do app.py vulnerável

Transcrição da sessão de validação conduzida seguindo a skill `vulnerability-analysis`, sobre o login de laboratório em `examples/sql-injection/app_vulneravel.py`. O print correspondente está em `prints/01-analise-sql-injection.png`.

---

**Estudante:** Analisa este app.py do meu laboratório como especialista em AppSec. É um login que monta o SQL juntando o que a pessoa digitou. Quero encontrar a falha, entender a exploração, a técnica do MITRE ATT&CK e a reescrita do código.

**Agente:** Antes do código, o contexto, porque ele muda a severidade: este login é só de laboratório, com usuários fictícios, ou guarda conta de verdade?

**Estudante:** Só laboratório. Dois usuários sintéticos, banco em memória, nada real.

**Agente:** Perfeito, escopo seguro para reproduzir. Olhando a consulta: ela é montada com f-string a partir do usuário e da senha. A causa raiz é a falta de separação entre comando e dado — o texto digitado é interpretado como parte do SQL. O sintoma é o login aceitar entrada sem credencial válida. Quer prever antes de eu mostrar? Se o usuário digitado for `' OR '1'='1' --`, o que a condição da consulta vira?

**Estudante:** Vira sempre verdadeira, e o comentário corta a verificação da senha. Entra sem saber a senha.

**Agente:** Isso. E um detalhe que o teste de regressão revelou: sem o `--` final, o mesmo payload falha, porque o `AND` da senha tem precedência sobre o `OR`. Evidência boa registra até a tentativa que não funcionou. Classificação: CWE-89, família Injection da OWASP, e no MITRE ATT&CK a técnica principal é T1190, Exploit Public-Facing Application, porque é assim que essa falha daria acesso inicial numa aplicação exposta; entrar com a conta de outra pessoa é a consequência T1078, Valid Accounts.

**Estudante:** E a severidade?

**Agente:** Neste laboratório isolado, risco prático baixo. Se fosse um login real exposto, impacto alto — confidencialidade e integridade da conta — e probabilidade alta, porque a técnica é conhecida e não exige autenticação prévia. Pela matriz, crítica. A ficha registra os dois contextos para não confundir exercício com incidente.

**Estudante:** Como fica a reescrita?

**Agente:** Consulta parametrizada: SQL fixo, valores como parâmetros, e o banco nunca interpreta a entrada como comando. De quebra, defesa em profundidade: senha guardada só como hash com salt. A versão está em `app_corrigido.py`. Mas correção sem prova é opinião: na próxima evidência, a gente roda a nova varredura com teste de regressão.
