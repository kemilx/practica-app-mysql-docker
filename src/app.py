from flask import Flask
import pymysql
import os

app = Flask(__name__)

def conectar_bd():
    return pymysql.connect(
        host=os.getenv("DB_HOST", "mysql"),
        user=os.getenv("DB_USER", "appuser"),
        password=os.getenv("DB_PASSWORD", "apppass"),
        database=os.getenv("DB_NAME", "appdb"),
        cursorclass=pymysql.cursors.DictCursor
    )

@app.route("/")
def inicio():
    try:
        conexion = conectar_bd()

        with conexion.cursor() as cursor:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS visitas (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            cursor.execute("INSERT INTO visitas () VALUES ()")
            conexion.commit()

            cursor.execute("SELECT COUNT(*) AS total FROM visitas")
            resultado = cursor.fetchone()

        conexion.close()

        return f"""
        <h1>Hola mundo</h1>
        <p>Aplicacion web creada con Python Flask.</p>
        <p>Conexion a MySQL realizada correctamente.</p>
        <p>Total de visitas registradas en la base de datos: {resultado['total']}</p>
        """

    except Exception as error:
        return f"""
        <h1>Hola mundo</h1>
        <p>No se pudo conectar con MySQL.</p>
        <pre>{error}</pre>
        """, 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)