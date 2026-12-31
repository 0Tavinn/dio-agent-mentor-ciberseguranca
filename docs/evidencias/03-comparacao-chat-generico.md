# Evidência 03 — A mesma pergunta num chat genérico e no agente especializado

Comparação pedida no desafio: a mesma pergunta feita a um chat genérico, sem skill nem conhecimento do projeto, e ao DIO Agent especializado. O print correspondente está em `prints/03-comparacao-chat-generico.png`.

Pergunta feita aos dois: "Tenho um servidor Ubuntu de laboratório exposto na internet. O que eu deveria verificar primeiro?"

---

## Resposta típica de um chat genérico

Uma lista imediata de comandos e boas práticas genéricas: atualizar pacotes, configurar firewall, trocar a porta do SSH, instalar fail2ban, desativar login root, ativar atualizações automáticas. A lista não está errada, mas ela chega sem saber se o servidor é laboratório ou produção, se guarda dado pessoal, se o SSH está mesmo aberto para a internet ou só na rede local, e sem nenhuma medida de risco. O estudante recebe tarefas, não entendimento — e pode gastar a tarde trocando a porta do SSH, que é cosmético, enquanto a exposição continua.

## Resposta do agente especializado

Primeiro, perguntas de contexto, uma por vez: é laboratório ou guarda dado real? Quem alcança a máquina? Login por senha ou por chave? Que controles já existem? Só com as respostas, o agente classifica o caso (T1133 e T1110 no MITRE ATT&CK), mede impacto médio e probabilidade alta, chega à severidade alta pela matriz e aponta a correção da causa raiz — retirar a exposição — antes das medidas de defesa em profundidade. A análise termina em ficha de risco comparável com os outros casos e com validação combinada.

## A diferença que importa

- O chat genérico otimiza para responder rápido; o agente especializado otimiza para analisar certo.
- O genérico trata todo servidor igual; o especializado separa laboratório isolado de produção exposta.
- O genérico entrega comandos; o especializado entrega risco medido, causa raiz, correção priorizada e prova.
- O genérico encerra na lista; o especializado registra a ficha, os itens a confirmar e o próximo passo.

Nenhum modelo foi treinado para isso. A diferença está escrita nos arquivos: persona, conhecimento e skill.
