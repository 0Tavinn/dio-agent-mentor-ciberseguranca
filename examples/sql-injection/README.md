# Laboratório: SQL Injection em login, antes e depois

Exemplo trabalhado da skill `vulnerability-analysis`, só com usuários sintéticos e banco SQLite em memória. Nada aqui toca sistema real.

## Arquivos

- `app_vulneravel.py` — login que monta a consulta SQL juntando o texto digitado. É a versão com a falha, mantida de propósito para estudo.
- `app_corrigido.py` — mesmo login com consulta parametrizada e senha guardada como hash PBKDF2 com salt.
- `test_sql_injection.py` — 10 testes de regressão que provam a falha na versão vulnerável e a mitigação na corrigida, sem quebrar o login legítimo.

## Como rodar

```bash
python3 app_vulneravel.py
python3 app_corrigido.py
python3 -m unittest test_sql_injection -v
```

## A análise, em resumo

**Fraqueza:** a consulta é montada com f-string a partir do usuário e da senha digitados. A entrada deixa de ser só dado e passa a ser interpretada como parte do comando SQL.

**Causa raiz:** ausência de separação entre comando e dado. Não é falta de bloquear uma palavra ou uma aspa; é o desenho da consulta.

**Evidência no laboratório:** com o usuário sintético `' OR '1'='1' --` e qualquer senha, a versão vulnerável autentica sem credencial válida, porque a condição montada vira sempre verdadeira e o restante da consulta é comentado. Detalhe que o teste revelou: sem o comentário final, o mesmo payload falha, porque o `AND` da verificação de senha tem precedência sobre o `OR`. Registrar esse tipo de detalhe é parte da evidência, não vergonha.

**Classificação:** CWE-89 (SQL Injection); família Injection da OWASP; MITRE ATT&CK T1190, Exploit Public-Facing Application, porque é assim que a falha seria usada para acesso inicial numa aplicação exposta, com T1078, Valid Accounts, como consequência direta ao entrar com conta alheia.

**Risco neste contexto:** impacto alto se fosse um login real (confidencialidade e integridade da conta comprometidas), probabilidade alta numa aplicação exposta sem autenticação prévia, severidade crítica pela matriz. No laboratório isolado, com dados fictícios, o risco prático é baixo — e é exatamente essa diferença que a ficha de risco registra.

**Correção:** consulta parametrizada, com o SQL fixo e os valores como parâmetros. Defesa em profundidade: hash de senha com salt (PBKDF2 neste exemplo; Argon2 ou bcrypt em produção), comparação em tempo constante e, num sistema real, MFA, limite de tentativas e logs de autenticação.

**Validação:** os 10 testes passam. Os três cenários de bypass (OR, comentário e UNION) autenticam ou tentam extrair na versão vulnerável e são recusados na corrigida; login válido, senha errada e usuário inexistente se comportam como esperado; a senha não fica em texto puro no banco.
