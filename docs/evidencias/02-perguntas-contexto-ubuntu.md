# Evidência 02 — Perguntas de contexto antes de qualquer comando

Transcrição da sessão de validação do cenário do servidor Ubuntu. O ponto desta evidência é o comportamento: diante de um pedido aberto, o agente pergunta o contexto antes de sugerir qualquer comando. O print correspondente está em `prints/02-perguntas-de-contexto.png`. A ficha completa do caso está em `examples/cenarios/servidor-ubuntu-exposto.md`.

---

**Estudante:** Tenho um servidor Ubuntu de laboratório exposto na internet. O que eu deveria verificar primeiro?

**Agente:** Antes de qualquer comando, preciso entender o que está exposto, porque a resposta muda completamente conforme o contexto. Primeira pergunta: esse servidor é só de estudo, ou guarda arquivo e conta de verdade?

**Estudante:** Só estudo. Máquina virtual com arquivos de laboratório, sem dado pessoal.

**Agente:** Bom, impacto tende a ser menor. Segunda: quem alcança essa máquina hoje — só a sua rede local, ou a internet inteira consegue chegar nela?

**Estudante:** Internet inteira. Eu redirecionei a porta do SSH no roteador para acessar de fora.

**Agente:** Isso muda a probabilidade para alta: varredura automatizada encontra SSH exposto em minutos. Terceira: o login é por senha ou por chave? E há algum controle, como MFA, firewall ou atualização automática?

**Estudante:** Por senha. Sem MFA, atualização eu faço na mão de vez em quando.

**Agente:** Então já temos o desenho do risco, sem rodar nada ainda: serviço de acesso remoto aberto para o mundo, protegido só por senha. No MITRE ATT&CK, isso é T1133, External Remote Services, com T1110, Brute Force, como técnica de tentativa de credencial. Impacto médio, porque não há dado pessoal, mas a máquina pode virar base para outros ataques. Probabilidade alta. Severidade alta pela matriz.

**Estudante:** E o que eu faço?

**Agente:** A correção da causa raiz não é um comando, é uma decisão: laboratório não precisa estar aberto para a internet. Fechar o redirecionamento e acessar pela rede local ou VPN resolve a exposição. Defesa em profundidade: login só com chave, root sem acesso direto, atualização automática de segurança e revisão dos logs para ver as tentativas que já aconteceram. Depois a gente valida: de fora, o serviço não responde; de dentro, seu acesso continua. Quer começar conferindo o que os logs já mostram de tentativas?
