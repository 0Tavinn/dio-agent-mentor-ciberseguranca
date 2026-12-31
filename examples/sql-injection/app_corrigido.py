"""Login de laboratório CORRIGIDO, com consulta parametrizada.

Correção da causa raiz do SQL Injection: o comando SQL é fixo e os valores
digitados viajam separados, como parâmetros. O banco nunca interpreta a
entrada do usuário como parte do comando, então aspas e operadores digitados
são tratados como texto comum.

Defesa em profundidade somada à correção: a senha não é guardada em texto
puro. Guardamos apenas o hash PBKDF2 com salt por usuário e comparamos em
tempo constante. Em produção, prefira Argon2 ou bcrypt, algoritmos próprios
para senhas.
"""

import hashlib
import hmac
import os
import sqlite3

USUARIOS_SINTETICOS = [
    ("ana.lab", "senha-lab-ana"),
    ("bruno.lab", "senha-lab-bruno"),
]

ITERACOES_PBKDF2 = 120_000


def _hash_senha(senha: str, salt: bytes) -> bytes:
    return hashlib.pbkdf2_hmac("sha256", senha.encode(), salt, ITERACOES_PBKDF2)


def criar_banco() -> sqlite3.Connection:
    """Cria o banco de laboratório em memória, só com dados fictícios."""
    conexao = sqlite3.connect(":memory:")
    conexao.execute(
        "CREATE TABLE usuarios ("
        "nome TEXT PRIMARY KEY, salt BLOB NOT NULL, senha_hash BLOB NOT NULL)"
    )
    for nome, senha in USUARIOS_SINTETICOS:
        salt = os.urandom(16)
        conexao.execute(
            "INSERT INTO usuarios (nome, salt, senha_hash) VALUES (?, ?, ?)",
            (nome, salt, _hash_senha(senha, salt)),
        )
    conexao.commit()
    return conexao


def autenticar(conexao: sqlite3.Connection, usuario: str, senha: str) -> bool:
    """Autentica com consulta parametrizada: entrada é dado, nunca comando."""
    cursor = conexao.execute(
        "SELECT salt, senha_hash FROM usuarios WHERE nome = ?", (usuario,)
    )
    registro = cursor.fetchone()
    if registro is None:
        return False
    salt, senha_hash = registro
    return hmac.compare_digest(_hash_senha(senha, salt), senha_hash)


if __name__ == "__main__":
    banco = criar_banco()
    print("Login válido:", autenticar(banco, "ana.lab", "senha-lab-ana"))
    print("Senha errada:", autenticar(banco, "ana.lab", "senha-errada"))
