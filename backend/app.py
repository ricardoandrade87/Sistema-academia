from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
from contextlib import closing
from pathlib import Path

from routes.aluno_routes import aluno_bp
from routes.auth_routes import auth_bp
from routes.exercicio_routes import exercicio_bp
from routes.ficha_routes import ficha_bp
from routes.professor_routes import professor_bp

from config.database import get_db_connection, init_db


# Caminhos do frontend
PROJECT_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = PROJECT_DIR / "frontend"
PAGES_DIR = FRONTEND_DIR / "pages"
CSS_DIR = FRONTEND_DIR / "css"
JS_DIR = FRONTEND_DIR / "js"


app = Flask(__name__)

CORS(app)


# Registro das rotas da API
app.register_blueprint(auth_bp)
app.register_blueprint(aluno_bp)
app.register_blueprint(ficha_bp)
app.register_blueprint(exercicio_bp)
app.register_blueprint(professor_bp)


# Inicialização do banco de dados
init_db()


# Página inicial: login
@app.get("/")
def pagina_inicial():
    return send_from_directory(PAGES_DIR, "login.html")


# Arquivos HTML
@app.get("/<path:pagina>")
def paginas(pagina):
    return send_from_directory(PAGES_DIR, pagina)


# Arquivos CSS
@app.get("/css/<path:arquivo>")
def arquivos_css(arquivo):
    return send_from_directory(CSS_DIR, arquivo)


# Arquivos JavaScript
@app.get("/js/<path:arquivo>")
def arquivos_js(arquivo):
    return send_from_directory(JS_DIR, arquivo)


# Verificação de funcionamento
@app.get("/health")
def health_check():
    with closing(get_db_connection()) as conn:
        tabelas = conn.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
            AND name NOT LIKE 'sqlite_%';
        """).fetchall()

    return jsonify({
        "status": "ok",
        "tabelas_encontradas": [t["name"] for t in tabelas]
    })


# Execução local para desenvolvimento
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )