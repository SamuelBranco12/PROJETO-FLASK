import os
import time
import mysql.connector
from flask import Flask

app = Flask(__name__)

def get_db_connection():
    for _ in range(10):
        try:
            return mysql.connector.connect(
                host=os.environ.get("DB_HOST", "db"),
                user=os.environ.get("MYSQL_USER"),
                password=os.environ.get("MYSQL_PASSWORD"),
                database=os.environ.get("MYSQL_DATABASE")
            )
        except mysql.connector.Error:
            time.sleep(2)
    raise Exception("Falha ao conectar ao MySQL.")

@app.route("/")
def index():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS acessos (
            id INT AUTO_INCREMENT PRIMARY KEY,
            data_acesso TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    cursor.execute("INSERT INTO acessos () VALUES ()")
    conn.commit()
    cursor.execute("SELECT COUNT(*) FROM acessos")
    total = cursor.fetchone()[0]
    cursor.close()
    conn.close()
    return f"""
    <h1>Arquitetura Multi-Contentor RASI - [Samuel]</h1>
    <p>Proxy: <b>Apache (httpd:2.4-alpine)</b> | App: <b>Flask (Python 3.14)</b> | BD: <b>MySQL 8.0</b></p>
    <p>Total de acessos registados no MySQL: <b>{total}</b></p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
