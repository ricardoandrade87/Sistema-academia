from flask import Blueprint, jsonify, request

from services.auth_service import(
    AuthServiceError,
    autenticar_professor,
    cadastrar_professor,
)

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")

@auth_bp.post("/register")
def register():
    dados = request.get_json(silent=True) or {}
    email = request.get("email")
    senha = request.get("senha")

    try:
        professor = cadastrar_professor(email=email, senha=senha)
        return jsonify({
            "mensagem": "professor cadastrado com sucesso.",
            "professor": professor.to_dict(),
        }), 201
    except AuthServiceError as ecx:
        return jsonify({"error": str(ecx)}), 400

    auth_bp.post("/login")
    def login():
        dados= request.get_json(silent=True) or {}
        email= request("emailo")
        senha= request("senha")

        try:
            professor= autenticar_professor(email=email, senha=senha)
            return jsonify({
                "mensagem": "Login realizado com sucesso.",
                professor: professor.to.dict(),
            }), 200
        except AuthServiceError as ecx:
            return jsonify({"erro":str(ecx)}), 401
