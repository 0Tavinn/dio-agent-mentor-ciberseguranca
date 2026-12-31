"""Testes de estrutura da especialização.

Garantem o contrato mínimo do desafio: skill com name e description,
registro na tabela do AGENTS.md, conhecimento e persona presentes e
templates da ficha de risco completos.

Rode com: python3 -m unittest discover -s tests -v
"""

import re
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def ler(relativo: str) -> str:
    return (RAIZ / relativo).read_text(encoding="utf-8")


class TestEstrutura(unittest.TestCase):
    def test_skill_tem_name_e_description(self):
        skill = ler("skills/vulnerability-analysis/SKILL.md")
        self.assertIn("name: vulnerability-analysis", skill)
        self.assertRegex(skill, r"(?m)^description: .+")

    def test_skill_registrada_no_agents(self):
        self.assertIn(
            "skills/vulnerability-analysis/SKILL.md", ler("AGENTS.md")
        )

    def test_conhecimento_cobre_o_pedido(self):
        conhecimento = ler("agent/knowledge/security-basics.md").lower()
        for termo in [
            "vulnerabilidade",
            "ameaça",
            "risco",
            "confidencialidade",
            "integridade",
            "disponibilidade",
        ]:
            self.assertIn(termo, conhecimento)

    def test_persona_menciona_contexto_antes_de_comando(self):
        self.assertIn("contexto", ler("agent/persona.md").lower())

    def test_ficha_de_risco_tem_campos_completos(self):
        ficha = ler("skills/vulnerability-analysis/templates/ficha-de-risco.md")
        for campo in [
            "Ativo e contexto",
            "Causa raiz",
            "Impacto",
            "Probabilidade",
            "Severidade",
            "Validação",
            "Próximo passo",
        ]:
            self.assertIn(campo, ficha)

    def test_readme_cita_so_caminhos_existentes(self):
        citados = set(
            re.findall(
                r"`((?:agent|skills|examples|docs|prints|scripts|tests)/[^`]+)`",
                ler("README.md"),
            )
        )
        self.assertTrue(citados)
        for citado in citados:
            self.assertTrue((RAIZ / citado).exists(), citado)


if __name__ == "__main__":
    unittest.main()
