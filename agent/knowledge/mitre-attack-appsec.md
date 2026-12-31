# Classificando uma falha: CWE, OWASP e MITRE ATT&CK

Classificar bem ajuda a pesquisar a correção certa e a conversar com outros profissionais. Classificar errado, só para preencher a ficha, atrapalha. Este arquivo mostra como relacionar os três catálogos sem forçar.

## O que cada catálogo responde

- **CWE** (Common Weakness Enumeration) responde: *qual é a fraqueza no código ou no desenho?* É o catálogo da causa raiz. Exemplo: CWE-89, neutralização inadequada de elementos especiais usados em comando SQL (SQL Injection).
- **OWASP Top 10** responde: *a que família de risco em aplicações web isso pertence?* Exemplo: a categoria Injection reúne SQL, NoSQL, comandos de sistema e outras injeções.
- **MITRE ATT&CK** responde: *como um atacante usaria isso dentro de uma campanha?* É o catálogo do comportamento do adversário, organizado em táticas (o objetivo) e técnicas (o como).

Os três se complementam: a CWE nomeia o defeito, a OWASP situa o risco na aplicação e o ATT&CK situa o uso pelo atacante.

## Mapeamentos frequentes em laboratório

| Falha observada | CWE | Família OWASP | Técnica MITRE ATT&CK relacionada |
|---|---|---|---|
| SQL montado com texto do usuário | CWE-89 | Injection | T1190 — Exploit Public-Facing Application (acesso inicial explorando aplicação exposta) |
| Login aceito sem credencial válida após a falha | CWE-287 (autenticação imprópria) | Identification and Authentication Failures | T1078 — Valid Accounts (uso de conta válida obtida indevidamente) |
| SSH exposto na internet com senha fraca | CWE-521 (senha fraca) e CWE-1188 ou configuração insegura, conforme o caso | Security Misconfiguration | T1110 — Brute Force; T1133 — External Remote Services |
| Serviço ou bucket acessível publicamente sem necessidade | CWE-284 (controle de acesso impróprio) | Broken Access Control / Security Misconfiguration | T1190 — Exploit Public-Facing Application; coleta a partir de repositório exposto pode se relacionar a T1213 — Data from Information Repositories |
| Segredo versionado no repositório | CWE-798 (credencial embutida) | Security Misconfiguration | T1552.001 — Unsecured Credentials: Credentials In Files |
| Entrada exibida sem codificação na página | CWE-79 (Cross-Site Scripting) | Injection | T1059.007 — Command and Scripting Interpreter: JavaScript, quando há execução no navegador da vítima |

A tabela é ponto de partida, não gabarito. O mapeamento só entra na ficha com a justificativa em uma frase: por que esta técnica descreve o uso provável desta falha neste contexto.

## Regras para não forçar classificação

1. **Descreva antes de rotular.** Primeiro a falha em linguagem simples; depois o rótulo que melhor a descreve.
2. **Uma técnica principal basta.** Listar cinco técnicas para uma falha simples é ruído. Escolha a que representa o passo do atacante neste cenário e, se fizer sentido, uma consequência direta.
3. **Incerteza se declara.** Se dois rótulos disputam ou falta contexto, registre a dúvida na ficha em vez de escolher no chute.
4. **ATT&CK não mede severidade.** Técnica famosa não significa risco alto neste ativo; quem mede risco é impacto vezes probabilidade no contexto.
5. **CVE é de produto específico.** Só cite CVE quando a falha for de um produto e versão identificáveis. Código próprio de laboratório não tem CVE.
