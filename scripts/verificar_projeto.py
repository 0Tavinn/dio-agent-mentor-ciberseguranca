"""Verificação pré-submissão do projeto, item a item do checklist do desafio.

Rode com: python3 scripts/verificar_projeto.py
Sai com código 0 se tudo passar, 1 se algum item falhar.
"""

import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
falhas = []


def checar(condicao: bool, descricao: str) -> None:
    estado = "ok  " if condicao else "FALHA"
    print(f"[{estado}] {descricao}")
    if not condicao:
        falhas.append(descricao)


def ler(relativo: str) -> str:
    caminho = RAIZ / relativo
    return caminho.read_text(encoding="utf-8") if caminho.exists() else ""


# Skill com name e description, registrada na tabela do AGENTS.md
skill = ler("skills/vulnerability-analysis/SKILL.md")
checar("name: vulnerability-analysis" in skill, "SKILL.md tem name igual ao nome da pasta")
checar(bool(re.search(r"^description: .+", skill, re.M)), "SKILL.md tem description")
agents = ler("AGENTS.md")
checar(
    "skills/vulnerability-analysis/SKILL.md" in agents,
    "skill aparece na tabela do AGENTS.md",
)

# Arquivos obrigatórios do desafio existem e têm conteúdo
obrigatorios = [
    "README.md",
    "AGENTS.md",
    "agent/persona.md",
    "agent/knowledge/security-basics.md",
    "skills/vulnerability-analysis/SKILL.md",
    "skills/vulnerability-analysis/README.md",
]
for relativo in obrigatorios:
    caminho = RAIZ / relativo
    checar(caminho.exists() and caminho.stat().st_size > 200, f"{relativo} existe e tem conteúdo")

# Todo caminho citado no README existe
readme = ler("README.md")
citados = sorted(set(re.findall(r"`((?:agent|skills|examples|docs|prints|scripts|tests)/[^`]+)`", readme)))
for citado in citados:
    checar((RAIZ / citado).exists(), f"caminho citado no README existe: {citado}")

# Sem emojis nos textos do projeto
emoji = re.compile(
    "[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F02F]"
)
com_emoji = []
for caminho in RAIZ.rglob("*"):
    if caminho.suffix in {".md", ".py"} and ".git" not in caminho.parts:
        if emoji.search(caminho.read_text(encoding="utf-8")):
            com_emoji.append(str(caminho.relative_to(RAIZ)))
checar(not com_emoji, f"sem emojis nos arquivos de texto {com_emoji or ''}")

# Segredos fora do repositório
checar(not (RAIZ / ".env").exists(), "nenhum .env versionado")
checar(".env" in ler(".gitignore"), ".env está no .gitignore")

# Testes do laboratório passam
resultado = subprocess.run(
    [sys.executable, "-m", "unittest", "test_sql_injection"],
    cwd=RAIZ / "examples" / "sql-injection",
    capture_output=True,
    text=True,
)
checar(resultado.returncode == 0, "testes de regressão do SQL Injection passam")

print()
if falhas:
    print(f"{len(falhas)} item(ns) falharam. Corrija antes de submeter.")
    sys.exit(1)
print("Checklist completo: projeto pronto para publicar e submeter o link do repositório.")
