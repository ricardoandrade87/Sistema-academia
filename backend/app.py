from contextlib import closing
from flask import Flask, jsonify
from flask_cors import CORS
from config.database import get_db_connection, init_db

app = Flask(__name__)
CORS(app)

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
