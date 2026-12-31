# Cenários analisados no mesmo formato

A melhoria escolhida neste projeto é a análise sempre no mesmo formato, com impacto, probabilidade e severidade justificados e validação por teste. O ganho aparece quando casos diferentes ficam lado a lado:

| Caso | Fraqueza principal | Impacto | Probabilidade | Severidade | Correção da causa raiz |
|---|---|---|---|---|---|
| Login com SQL Injection (`examples/sql-injection/`) | Consulta montada com texto do usuário (CWE-89) | Alto | Alta | Crítica | Consulta parametrizada |
| Servidor Ubuntu exposto (`servidor-ubuntu-exposto.md`) | SSH aberto para a internet só com senha | Médio | Alta | Alta | Retirar a exposição; acesso por chave |
| Armazenamento em nuvem público (`armazenamento-nuvem-publico.md`) | Permissão pública ampla com chave exposta (CWE-284) | Alto | Alta | Crítica até revogar a chave | Revogar a chave e tornar privado |

Lendo a tabela, a prioridade de ação fica óbvia sem reler cada ficha: primeiro o que é crítico e rápido de fechar (revogar a chave), depois a correção de código com teste, e a exposição do servidor junto, porque a correção dela também é rápida. É para isso que o formato padronizado serve: comparar, priorizar e acompanhar o que falta validar.

Cada ficha completa registra ainda evidência, classificação com justificativa, defesa em profundidade, riscos residuais e itens a confirmar. Severidade sem justificativa não entra na tabela.
