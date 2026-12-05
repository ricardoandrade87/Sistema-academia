from flask import Flask, jsonify
from flask_cors import CORS
from contextlib import closing

from routes.aluno_routes import aluno_bp
from routes.auth_routes import auth_bp
from routes.exercicio_routes import exercicio_bp
from routes.ficha_routes import ficha_bp
from routes.professor_routes import professor_bp

from config.database import get_db_connection, init_db


app = Flask(__name__)

CORS(app)

# Registro das rotas
app.register_blueprint(auth_bp)
app.register_blueprint(aluno_bp)
app.register_blueprint(ficha_bp)
app.register_blueprint(exercicio_bp)
app.register_blueprint(professor_bp)


# Inicialização do banco de dados
init_db()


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
        host="127.0.0.1",
        port=5000,
        debug=True
    )
