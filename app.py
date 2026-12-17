import sqlite3

def fazer_login (usuario, senha):
    conexao = sqlite3.connect('banco_de_dados.db')
    cursor = conexao.cursor()

    query = f"SELECT" * FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"

    cursor.execute(query)
    resultado = cursor.fetchone()
    conexao.close()

    if resultado:
        return "Acesso Permitido!"
    else:
        return "Acesso Negado."


python
import hashlib
import hmac
import os
import sqlite3

SCRYPT_N = 2**14
SCRYPT_R = 8
SCRYPT_P = 1
HASH_LENGTH = 64


def derive_password_hash(password: str, salt: bytes) -> bytes:
    return hashlib.scrypt(
        password.encode("utf-8"),
        salt=salt,
        n=SCRYPT_N,
        r=SCRYPT_R,
        p=SCRYPT_P,
        dklen=HASH_LENGTH,
    )


def create_schema(connection: sqlite3.Connection) -> None:
    connection.execute("""
        CREATE TABLE users (
            id INTEGER PRIMARY KEY,
            username TEXT NOT NULL UNIQUE,
            password_salt BLOB NOT NULL,
            password_hash BLOB NOT NULL
        )
    """)


def create_user(
    connection: sqlite3.Connection, username: str, password: str
) -> None:
    salt = os.urandom(16)
    password_hash = derive_password_hash(password, salt)

    connection.execute(
        """
        INSERT INTO users (username, password_salt, password_hash)
        VALUES (?, ?, ?)
        """,
        (username, salt, password_hash),
    )
    connection.commit()


def authenticate(
    connection: sqlite3.Connection, username: str, password: str
) -> tuple[int, str] | None:
    user = connection.execute(
        """
        SELECT id, username, password_salt, password_hash
        FROM users
        WHERE username = ?
        """,
        (username,),
    ).fetchone()

    if user is None:
        return None

    user_id, stored_username, salt, expected_hash = user
    supplied_hash = derive_password_hash(password, salt)

    if not hmac.compare_digest(supplied_hash, expected_hash):
        return None

    return user_id, stored_username


if name == "main":
    with sqlite3.connect(":memory:") as connection:
        create_schema(connection)
        create_user(connection, "alice", "uma-senha-de-exemplo")

        result = authenticate(connection, "alice", "uma-senha-de-exemplo")
        print("Autenticado" if result else "Credenciais inválidas")
