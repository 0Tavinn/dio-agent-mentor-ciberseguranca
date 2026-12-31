"""Login de laboratório VULNERÁVEL a SQL Injection.

Material de estudo defensivo, com usuários sintéticos e banco em memória.
A falha está em montar a consulta SQL juntando o texto digitado: a entrada
do usuário deixa de ser apenas dado e passa a ser interpretada como parte
do comando. Não use este padrão em nenhum sistema real.

A versão corrigida está em app_corrigido.py, e a prova da diferença está
em test_sql_injection.py.
"""

import sqlite3

USUARIOS_SINTETICOS = [
    ("ana.lab", "senha-lab-ana"),
    ("bruno.lab", "senha-lab-bruno"),
]


def criar_banco() -> sqlite3.Connection:
    """Cria o banco de laboratório em memória, só com dados fictícios."""
    conexao = sqlite3.connect(":memory:")
    conexao.execute(
        "CREATE TABLE usuarios (nome TEXT PRIMARY KEY, senha TEXT NOT NULL)"
    )
    conexao.executemany(
        "INSERT INTO usuarios (nome, senha) VALUES (?, ?)", USUARIOS_SINTETICOS
    )
    conexao.commit()
    return conexao


def autenticar(conexao: sqlite3.Connection, usuario: str, senha: str) -> bool:
    """Autentica montando o SQL com o texto digitado. É aqui que mora a falha."""
    consulta = (
        "SELECT nome FROM usuarios "
        f"WHERE nome = '{usuario}' AND senha = '{senha}'"
    )
    cursor = conexao.execute(consulta)
    return cursor.fetchone() is not None


if __name__ == "__main__":
    banco = criar_banco()
    print("Login válido:", autenticar(banco, "ana.lab", "senha-lab-ana"))
    print("Senha errada:", autenticar(banco, "ana.lab", "senha-errada"))
