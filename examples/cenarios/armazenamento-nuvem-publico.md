# Ficha de risco — Armazenamento em nuvem público sem necessidade

Cenário de infraestrutura para testar a skill fora de código: um bucket de estudos em nuvem configurado como público, contendo material de portfólio e, sem o estudante perceber, um arquivo de configuração com uma chave de acesso mascarada neste registro.

## Ativo e contexto

- Ativo: bucket de armazenamento em nuvem usado para publicar arquivos de portfólio.
- Ambiente: conta pessoal em nuvem, ambiente de estudos com exposição real na internet.
- Exposição: leitura pública para qualquer pessoa com o endereço; listagem do conteúdo permitida.
- Dados envolvidos: arquivos de portfólio públicos por intenção e um arquivo de configuração que não deveria estar ali, contendo uma chave de acesso.
- Controles existentes: conta com MFA; sem alerta de alteração de permissão; sem revisão periódica do conteúdo.

## Fraqueza e causa raiz

- Fraqueza em linguagem simples: permissão pública ampla demais para o conteúdo real do bucket.
- Causa raiz: configuração insegura por conveniência — publicar tudo de uma vez em vez de separar o que é público do que é privado — somada à ausência de revisão do que foi enviado.
- Sintoma observado: arquivo de configuração acessível pelo mesmo endereço público dos arquivos de portfólio.

## Evidência no laboratório

- Cenário reproduzido: acesso ao endereço público a partir de janela anônima, sem login, listando e abrindo os arquivos da própria conta.
- Resultado observado: listagem completa e download do arquivo de configuração.
- Resultado esperado: apenas os arquivos de portfólio deveriam ser públicos, sem listagem do restante.

## Classificação

- CWE: CWE-284, controle de acesso impróprio; CWE-798 quando há credencial exposta no arquivo.
- Família OWASP: Broken Access Control e Security Misconfiguration.
- MITRE ATT&CK (técnica principal): T1213, Data from Information Repositories, para a coleta a partir do repositório exposto; T1552.001, Credentials In Files, para a chave encontrada.
- Justificativa em uma frase: o atacante não explora código; ele lê o que a configuração deixou público e reutiliza a credencial encontrada.

## Avaliação de risco

- Impacto: alto. A chave exposta pode dar acesso a outros recursos da conta, com custo financeiro e comprometimento de confidencialidade e integridade além do bucket.
- Probabilidade: alta. Buckets públicos são varridos continuamente por ferramentas automatizadas; endereço previsível é encontrado sem esforço dirigido.
- Severidade pela matriz: crítica enquanto a chave estiver válida; cai para média após revogação e fechamento da permissão.

## Correção

- Correção da causa raiz: revogar a chave exposta imediatamente e gerar outra, guardada fora de qualquer arquivo publicável; tornar o bucket privado e publicar só o necessário, de preferência em bucket separado só de conteúdo público.
- Defesa em profundidade: bloquear acesso público no nível da conta quando a plataforma permitir; alerta para mudança de permissão; revisão do conteúdo antes de publicar; segredos em cofre ou variável de ambiente, nunca em arquivo de projeto.

## Validação

- Teste de regressão: em janela anônima, o endereço antigo não lista nem abre mais nada; a chave revogada é recusada ao ser testada pelo próprio dono.
- Uso legítimo preservado: os arquivos de portfólio continuam acessíveis pelo caminho público intencional, se houver.
- Resultado: a registrar após aplicar, com a data da revogação.

## Riscos residuais e itens a confirmar

- A chave foi usada por alguém no período de exposição? A confirmar nos logs de uso da conta.
- Outros buckets ou pastas com a mesma permissão: a confirmar com inventário da conta.

## Próximo passo

- Revogar a chave agora, antes de qualquer outra etapa, e só depois reorganizar as permissões.
