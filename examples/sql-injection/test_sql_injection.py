"""Testes de regressão do laboratório de SQL Injection.

Provam as duas metades da validação que a skill exige:
o cenário que explorava a falha passa na versão vulnerável e falha na
corrigida, enquanto o login legítimo continua funcionando nas duas.

Rode com: python3 -m unittest test_sql_injection -v
"""

import unittest

import app_corrigido
import app_vulneravel

# Entradas sintéticas clássicas de laboratório, usadas só contra o banco
# em memória deste exemplo, com usuários fictícios.
BYPASS_OR = "' OR '1'='1' --"
BYPASS_COMENTARIO = "ana.lab' --"
BYPASS_UNION = "' UNION SELECT nome FROM usuarios --"


class TestVersaoVulneravel(unittest.TestCase):
    def setUp(self):
        self.banco = app_vulneravel.criar_banco()

    def test_login_valido_funciona(self):
        self.assertTrue(
            app_vulneravel.autenticar(self.banco, "ana.lab", "senha-lab-ana")
        )

    def test_senha_errada_e_recusada(self):
        self.assertFalse(
            app_vulneravel.autenticar(self.banco, "ana.lab", "senha-errada")
        )

    def test_bypass_or_explora_a_falha(self):
        # Sem saber senha nenhuma, a condição montada vira sempre verdadeira.
        self.assertTrue(app_vulneravel.autenticar(self.banco, BYPASS_OR, "x"))


class TestVersaoCorrigida(unittest.TestCase):
    def setUp(self):
        self.banco = app_corrigido.criar_banco()

    def test_login_valido_continua_funcionando(self):
        self.assertTrue(
            app_corrigido.autenticar(self.banco, "ana.lab", "senha-lab-ana")
        )
        self.assertTrue(
            app_corrigido.autenticar(self.banco, "bruno.lab", "senha-lab-bruno")
        )

    def test_senha_errada_e_recusada(self):
        self.assertFalse(
            app_corrigido.autenticar(self.banco, "ana.lab", "senha-errada")
        )

    def test_usuario_inexistente_e_recusado(self):
        self.assertFalse(
            app_corrigido.autenticar(self.banco, "ninguem.lab", "senha-lab-ana")
        )

    def test_bypass_or_e_mitigado(self):
        self.assertFalse(app_corrigido.autenticar(self.banco, BYPASS_OR, "x"))

    def test_bypass_comentario_e_mitigado(self):
        self.assertFalse(
            app_corrigido.autenticar(self.banco, BYPASS_COMENTARIO, "x")
        )

    def test_bypass_union_e_mitigado(self):
        self.assertFalse(app_corrigido.autenticar(self.banco, BYPASS_UNION, "x"))

    def test_senha_nao_fica_em_texto_puro(self):
        cursor = self.banco.execute(
            "SELECT senha_hash FROM usuarios WHERE nome = ?", ("ana.lab",)
        )
        senha_hash = cursor.fetchone()[0]
        self.assertNotIn(b"senha-lab-ana", senha_hash)


if __name__ == "__main__":
    unittest.main()
