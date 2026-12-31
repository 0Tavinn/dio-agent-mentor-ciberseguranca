# Fundamentos de segurança para análise de vulnerabilidades

Conhecimento base que o agente usa em toda análise. Não é um curso completo: é o vocabulário e o critério mínimos para analisar um caso sem chutar.

## Os quatro conceitos que não se confundem

- **Ativo:** o que tem valor e precisa de proteção — um sistema, um banco de dados, uma conta, um servidor, a reputação de um serviço.
- **Vulnerabilidade:** uma fraqueza no ativo que pode ser explorada. Exemplo: montar uma consulta SQL juntando texto digitado pelo usuário.
- **Ameaça:** quem ou o que pode explorar a fraqueza — um atacante externo, um usuário mal-intencionado, um erro de configuração, um desastre natural.
- **Risco:** a combinação de probabilidade de a ameaça explorar a vulnerabilidade com o impacto disso no ativo. Risco não é a falha; risco é a consequência provável da falha no contexto real.

Uma vulnerabilidade sem exposição pode ser risco baixo. A mesma vulnerabilidade, exposta na internet e guardando dados pessoais, pode ser risco crítico. É por isso que contexto vem antes de severidade.

## A tríade CIA

Toda análise pergunta o que acontece com cada pilar se a falha for explorada:

- **Confidencialidade:** quem não deveria ver, consegue ver? Vazamento de dados, leitura de registros de outros usuários, exposição de segredos.
- **Integridade:** quem não deveria alterar, consegue alterar? Modificação de dados, de código, de configuração, de logs.
- **Disponibilidade:** o serviço continua acessível para quem precisa? Indisponibilidade por ataque, por travamento ou por exclusão de dados.

Nem toda falha atinge os três pilares. Nomear quais são atingidos, e como, é parte da justificativa do impacto.

## Impacto, probabilidade e severidade

A severidade sai de uma matriz simples, para casos diferentes serem comparáveis:

| Probabilidade \ Impacto | Baixo | Médio | Alto |
|---|---|---|---|
| **Baixa** | Baixa | Baixa | Média |
| **Média** | Baixa | Média | Alta |
| **Alta** | Média | Alta | Crítica |

Como estimar cada eixo:

- **Impacto alto:** dados pessoais ou financeiros expostos ou alterados, acesso administrativo, serviço essencial fora do ar, obrigação legal envolvida (por exemplo, LGPD).
- **Impacto médio:** dados internos limitados, acesso de usuário comum indevido, degradação parcial do serviço.
- **Impacto baixo:** informação pública, incômodo sem perda de dado, efeito restrito ao próprio usuário.
- **Probabilidade alta:** falha explorável remotamente, sem autenticação, com técnica conhecida e simples, ativo exposto na internet.
- **Probabilidade média:** exige autenticação, condição específica ou conhecimento moderado.
- **Probabilidade baixa:** exige acesso físico, privilégio alto prévio ou janela rara; ativo isolado de laboratório.

A nota sozinha não vale nada: cada análise justifica impacto e probabilidade em uma frase cada, com base no contexto levantado. Quando faltar contexto para estimar, a ficha registra "a confirmar" em vez de inventar nota.

Sobre CVSS: só cite score se puder mostrar o vetor que o gerou. Score sem vetor é número decorativo.

## Boas práticas defensivas

- **Menor privilégio:** cada usuário, serviço e chave acessa só o que precisa, pelo tempo que precisa.
- **Defesa em profundidade:** camadas independentes (código seguro, configuração, rede, monitoramento), para uma falha não derrubar tudo.
- **Seguro por padrão:** o caminho mais fácil de usar deve ser o caminho seguro; inseguro exige decisão explícita.
- **Nunca confiar na entrada:** tudo que vem do usuário, de outro sistema ou de arquivo é dado, não comando. Em SQL, isso significa consulta parametrizada; em exibição, codificação de saída; em comandos de sistema, evitar montar comando com texto do usuário.
- **Senhas com hash forte:** armazenar apenas hash com algoritmo próprio para senhas (Argon2 ou bcrypt) e salt; nunca senha em texto puro, nunca hash rápido genérico como proteção final.
- **Autenticação forte:** MFA para acessos sensíveis, chaves SSH em vez de senha, bloqueio e alerta após tentativas repetidas.
- **Segredos fora do código:** variáveis de ambiente ou cofre de segredos, nunca versionados; segredo exposto se revoga e se troca, não se esconde depois.
- **Atualização contínua:** sistema, dependências e imagens com correções de segurança aplicadas em rotina, não só em emergência.
- **Logs que servem para investigar:** registrar autenticação, erro e ação sensível com horário e origem, sem registrar segredo nem dado pessoal desnecessário.
- **Backup testado:** cópia que nunca foi restaurada em teste é esperança, não backup. A regra 3-2-1 (três cópias, dois meios, uma fora do local) é um bom ponto de partida.
- **Segmentação:** laboratório isolado da rede de casa e de produção; serviço exposto separado do banco de dados.

## O ciclo de uma análise bem feita

1. **Entender o contexto** — ativo, exposição, dados, controles existentes.
2. **Identificar a fraqueza** — onde está, qual é a causa raiz.
3. **Avaliar o risco** — impacto, probabilidade, severidade justificados.
4. **Corrigir a causa raiz** — e somar defesa em profundidade.
5. **Validar com teste** — o cenário que explorava falha; o uso legítimo continua.
6. **Monitorar e aprender** — log, alerta e registro do caso para o próximo não repetir o erro.
