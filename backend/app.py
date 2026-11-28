from routes.aluno_routes import aluno_bp
from routes.auth_routes import auth_bp
from routes.exercicio_routes import exercicio_bp
from routes.ficha_routes import ficha_bp
from routes.professor_routes import professor_bp
from contextlib import closing
from flask import Flask, jsonify
from flask_cors import CORS
from config.database import get_db_connection, init_db

app = Flask(__name__)
CORS(app)

app.register_blueprint(auth_bp)
app.register_blueprint(aluno_bp)
app.register_blueprint(ficha_bp)
app.register_blueprint(exercicio_bp)
app.register_blueprint(professor_bp)

#cria e garante as tabelas ao carregar o app
init_db()

@app.get("/health")
def health_check():
    with closing(get_db_connection()) as conn:
        tabelas = conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%';"
        ).fetchall()
    return jsonify({
        "status":"ok",
        "tabelas_encontradas":[t["name"]for t in tabelas], 
    })

if (__name__) == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
    
