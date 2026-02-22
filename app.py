from flask import Flask, send_file, render_template
import asyncio
from extraer import extraer_links

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/extraer")
def ejecutar():
    cantidad = asyncio.run(extraer_links())
    return f"✅ Se extrajeron {cantidad} enlaces.<br><a href='/descargar'>Descargar TXT</a>"


@app.route("/descargar")
def descargar():
    return send_file("partidos_explicativo.txt", as_attachment=True)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
