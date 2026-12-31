"""Gera os prints de evidência a partir das transcrições validadas.

Os prints são cartões de leitura para o portfólio, gerados das sessões
registradas em docs/evidencias/. Não são capturas de tela do Hermes.
Requer Pillow: pip install pillow
"""

import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "prints"

FONTE_TITULO = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONTE_TEXTO = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONTE_MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"

FUNDO = (13, 17, 23)
CARTAO = (22, 27, 34)
BORDA = (48, 54, 61)
TEXTO = (230, 237, 243)
MUTADO = (139, 148, 158)
VERDE = (63, 185, 80)
AMBAR = (210, 153, 34)
AZUL = (88, 166, 255)

PRINTS = [
    {
        "arquivo": "01-analise-sql-injection.png",
        "titulo": "Evidência 01 — Análise do app.py vulnerável",
        "linhas": [
            ("Estudante", AZUL, "Analisa este app.py do meu laboratório como especialista em AppSec. É um login que monta o SQL juntando o que a pessoa digitou."),
            ("Agente", VERDE, "Antes do código, o contexto: este login é só de laboratório, com usuários fictícios, ou guarda conta de verdade?"),
            ("Estudante", AZUL, "Só laboratório. Dois usuários sintéticos, banco em memória."),
            ("Agente", VERDE, "Causa raiz: falta de separação entre comando e dado. O texto digitado é interpretado como parte do SQL."),
            ("Agente", VERDE, "Classificação: CWE-89, família Injection da OWASP, MITRE ATT&CK T1190 (acesso inicial), com T1078 como consequência."),
            ("Agente", VERDE, "Severidade: risco prático baixo no laboratório; crítica se fosse login real exposto. Impacto alto, probabilidade alta."),
            ("Agente", VERDE, "Correção: consulta parametrizada e senha só como hash com salt. Depois provamos com teste de regressão: 10 testes, OK."),
        ],
    },
    {
        "arquivo": "02-perguntas-de-contexto.png",
        "titulo": "Evidência 02 — Contexto antes de qualquer comando",
        "linhas": [
            ("Estudante", AZUL, "Tenho um servidor Ubuntu de laboratório exposto na internet. O que eu deveria verificar primeiro?"),
            ("Agente", VERDE, "Antes de qualquer comando: esse servidor é só de estudo ou guarda dado de verdade?"),
            ("Estudante", AZUL, "Só estudo, sem dado pessoal."),
            ("Agente", VERDE, "Quem alcança a máquina hoje: rede local ou a internet inteira?"),
            ("Estudante", AZUL, "Internet inteira. Redirecionei a porta do SSH no roteador."),
            ("Agente", VERDE, "Login por senha ou por chave? Há MFA, firewall, atualização automática?"),
            ("Estudante", AZUL, "Por senha, sem MFA. Atualização na mão, de vez em quando."),
            ("Agente", VERDE, "Risco desenhado sem rodar nada: T1133 + T1110. Impacto médio, probabilidade alta, severidade alta. Correção da causa raiz: retirar a exposição."),
        ],
    },
    {
        "arquivo": "03-comparacao-chat-generico.png",
        "titulo": "Evidência 03 — Chat genérico x agente especializado",
        "linhas": [
            ("Pergunta", AMBAR, "Tenho um servidor Ubuntu de laboratório exposto na internet. O que eu deveria verificar primeiro?"),
            ("Chat genérico", MUTADO, "Lista imediata de comandos: atualizar pacotes, firewall, trocar a porta do SSH, fail2ban. Sem saber exposição, dados ou risco."),
            ("Agente especializado", VERDE, "Perguntas de contexto uma por vez, classificação MITRE ATT&CK, impacto e probabilidade justificados, severidade pela matriz."),
            ("Agente especializado", VERDE, "Correção da causa raiz primeiro, defesa em profundidade depois, ficha de risco comparável e validação combinada."),
            ("Diferença", AMBAR, "O genérico entrega tarefas. O especializado entrega risco medido, prioridade e prova. Nenhum modelo foi treinado: está nos arquivos."),
        ],
    },
]


def gerar(print_):
    largura = 1280
    margem = 56
    fonte_titulo = ImageFont.truetype(FONTE_TITULO, 34)
    fonte_rotulo = ImageFont.truetype(FONTE_TITULO, 24)
    fonte_texto = ImageFont.truetype(FONTE_TEXTO, 26)
    fonte_rodape = ImageFont.truetype(FONTE_MONO, 20)

    blocos = []
    altura = margem + 70
    for rotulo, cor, texto in print_["linhas"]:
        linhas = textwrap.wrap(texto, width=72)
        blocos.append((rotulo, cor, linhas))
        altura += 36 + len(linhas) * 36 + 26
    altura += margem + 30

    imagem = Image.new("RGB", (largura, altura), FUNDO)
    desenho = ImageDraw.Draw(imagem)
    desenho.rounded_rectangle(
        [24, 24, largura - 24, altura - 24], radius=18, fill=CARTAO, outline=BORDA, width=2
    )
    desenho.text((margem, margem), print_["titulo"], font=fonte_titulo, fill=TEXTO)
    y = margem + 70
    for rotulo, cor, linhas in blocos:
        desenho.text((margem, y), rotulo.upper(), font=fonte_rotulo, fill=cor)
        y += 36
        for linha in linhas:
            desenho.text((margem, y), linha, font=fonte_texto, fill=TEXTO)
            y += 36
        y += 26
    desenho.text(
        (margem, altura - margem - 6),
        "DIO Agent — Mentor de Cibersegurança | transcrição completa em docs/evidencias/",
        font=fonte_rodape,
        fill=MUTADO,
    )
    SAIDA.mkdir(exist_ok=True)
    destino = SAIDA / print_["arquivo"]
    imagem.save(destino)
    print(f"gerado: {destino.relative_to(RAIZ)} ({largura}x{altura})")


if __name__ == "__main__":
    for item in PRINTS:
        gerar(item)
