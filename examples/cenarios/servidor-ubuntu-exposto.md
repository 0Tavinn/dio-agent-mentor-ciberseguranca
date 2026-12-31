# Ficha de risco — Servidor Ubuntu de laboratório exposto na internet

Cenário descrito pelo estudante: "Tenho um servidor Ubuntu de laboratório exposto na internet. O que eu deveria verificar primeiro?" A skill não responde com comando: primeiro levanta contexto. Esta ficha registra o caso depois das perguntas de contexto respondidas.

## Ativo e contexto

- Ativo: máquina virtual Ubuntu usada para estudos de Linux e redes.
- Ambiente: laboratório, mas com endereço alcançável pela internet.
- Exposição: internet inteira, via redirecionamento de porta no roteador.
- Dados envolvidos: nenhum dado pessoal; arquivos de estudo e chaves de laboratório.
- Controles existentes: usuário comum sem sudo direto, atualizações manuais, sem MFA, login SSH por senha, sem monitoramento de logs.

## Fraqueza e causa raiz

- Fraqueza em linguagem simples: serviço de acesso remoto (SSH) alcançável por qualquer pessoa na internet, aceitando senha como único fator.
- Causa raiz: exposição desnecessária combinada com autenticação fraca para o nível de exposição. O problema não é o SSH existir; é ele estar aberto para o mundo com senha.
- Sintoma observado: tentativas de login de endereços desconhecidos nos logs, comportamento típico de varredura automatizada.

## Evidência no laboratório

- Cenário reproduzido: revisão dos logs de autenticação da própria máquina e conferência das portas escutando nela.
- Resultado observado: tentativas repetidas de senha contra usuários comuns (root, admin, ubuntu), nenhuma bem-sucedida.
- Resultado esperado: nenhuma tentativa externa deveria sequer alcançar o serviço de um laboratório de estudo.

## Classificação

- CWE: CWE-521 (senha fraca) quando a senha é previsível; configuração insegura de exposição como fraqueza principal do desenho.
- Família OWASP: Security Misconfiguration.
- MITRE ATT&CK (técnica principal): T1110, Brute Force, sobre T1133, External Remote Services.
- Justificativa em uma frase: o atacante alcança um serviço remoto exposto e tenta credenciais até acertar, sem precisar de nenhuma falha de código.

## Avaliação de risco

- Impacto: médio. Sem dados pessoais, o prejuízo é a máquina virar base para outros ataques e a perda dos arquivos de estudo; confidencialidade e integridade do laboratório ficam comprometidas se o acesso cair.
- Probabilidade: alta. Varredura automatizada encontra SSH exposto em minutos, e senha é o fator mais fraco possível para essa exposição.
- Severidade pela matriz: alta.

## Correção

- Correção da causa raiz: retirar a exposição direta. Acesso ao laboratório por VPN ou pela rede local; se o acesso externo for indispensável, restringir a origem por firewall aos endereços conhecidos.
- Defesa em profundidade: login SSH só com chave, senha desativada; root sem login direto; atualizações automáticas de segurança; fail2ban ou equivalente; revisão periódica dos logs; snapshot da máquina antes de experimentos.

## Validação

- Teste de regressão: de uma rede externa, o serviço não responde mais; de dentro da rede autorizada, o acesso com chave funciona.
- Uso legítimo preservado: o estudante continua acessando o laboratório pelo caminho autorizado.
- Resultado: a registrar após aplicar, com data e evidência dos logs sem novas tentativas externas.

## Riscos residuais e itens a confirmar

- Outros serviços escutando na máquina além do SSH: a confirmar com inventário de portas.
- Senha do usuário reutilizada em outro serviço: a confirmar; se for, trocar nos dois lugares.

## Próximo passo

- Fechar o redirecionamento de porta e migrar o acesso para chave SSH, registrando a validação nesta ficha.
