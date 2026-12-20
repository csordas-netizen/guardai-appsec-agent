import sqlite3


def login_vulneravel(usuario: str, senha: str) -> bool:
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute("CREATE TABLE users (user TEXT, pass TEXT)")
    cur.execute("INSERT INTO users VALUES ('admin', '1234')")

    # Falha intencional de laboratorio (SQL Injection - T1190)
    query = f"SELECT * FROM users WHERE user = '{usuario}' AND pass = '{senha}'"
    return cur.execute(query).fetchone() is not None


def login_seguro(usuario: str, senha: str) -> bool:
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute("CREATE TABLE users (user TEXT, pass TEXT)")
    cur.execute("INSERT INTO users VALUES ('admin', '1234')")

    query = "SELECT * FROM users WHERE user = ? AND pass = ?"
    return cur.execute(query, (usuario, senha)).fetchone() is not None


if __name__ == "__main__":
    payload_user = "admin' --"
    print("Vulneravel (bypass):", login_vulneravel(payload_user, "qualquer"))
    print("Seguro (bypass):    ", login_seguro(payload_user, "qualquer"))
    print("Seguro (valido):    ", login_seguro("admin", "1234"))
