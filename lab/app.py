"""
Versão corrigida do laboratório local de AppSec.
Mitigação aplicada: consultas SQL parametrizadas (placeholders '?')
e comparação segura de credenciais com hash salted (PBKDF2-HMAC-SHA256).
"""

import hashlib
import hmac
import os
import sqlite3


def gerar_hash_senha(senha_texto, sal=None):
    """Gera sal e hash PBKDF2-HMAC-SHA256 para armazenamento seguro em laboratório."""
    if sal is None:
        sal = os.urandom(16)
    hash_derivado = hashlib.pbkdf2_hmac(
        "sha256", senha_texto.encode("utf-8"), sal, 100_000
    )
    return sal, hash_derivado


def inicializar_banco_laboratorio():
    """Cria um banco SQLite em memória com dados fictícios e senhas com hash."""
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()

    cursor.execute(
        """
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome_usuario TEXT NOT NULL UNIQUE,
            sal BLOB NOT NULL,
            hash_senha BLOB NOT NULL,
            perfil TEXT NOT NULL
        )
        """
    )

    dados_ficticios = [
        ("admin_lab", "senha_ficticia_admin_123", "administrador"),
        ("analista_dados", "senha_ficticia_analista_456", "analista"),
    ]

    for nome_usuario, senha_texto, perfil in dados_ficticios:
        sal, hash_senha = gerar_hash_senha(senha_texto)
        cursor.execute(
            """
            INSERT INTO usuarios (nome_usuario, sal, hash_senha, perfil)
            VALUES (?, ?, ?, ?)
            """,
            (nome_usuario, sal, hash_senha, perfil),
        )

    conexao.commit()
    return conexao


def autenticar_usuario(conexao, nome_usuario, senha):
    """Autentica um usuário de forma segura usando consulta parametrizada."""
    cursor = conexao.cursor()

    consulta_sql = (
        "SELECT id, nome_usuario, sal, hash_senha, perfil "
        "FROM usuarios WHERE nome_usuario = ?"
    )
    cursor.execute(consulta_sql, (nome_usuario,))
    registro = cursor.fetchone()

    if registro is None:
        return {"autenticado": False}

    sal_armazenado = registro[2]
    hash_armazenado = registro[3]
    _, hash_calculado = gerar_hash_senha(senha, sal_armazenado)

    if hmac.compare_digest(hash_armazenado, hash_calculado):
        return {
            "autenticado": True,
            "id": registro[0],
            "nome_usuario": registro[1],
            "perfil": registro[4],
        }

    return {"autenticado": False}


if __name__ == "__main__":
    banco = inicializar_banco_laboratorio()
    resultado_valido = autenticar_usuario(
        banco, "analista_dados", "senha_ficticia_analista_456"
    )
    resultado_tentativa_sqli = autenticar_usuario(
        banco, "' OR '1'='1", "qualquer_coisa"
    )
    print("Login legítimo:", resultado_valido)
    print("Tentativa de SQL Injection bloqueada:", resultado_tentativa_sqli)
    banco.close()