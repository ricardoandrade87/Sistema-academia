from contextlib import closing
from flask import Blueprint, jsonify, request

from config.database import get_db_connection
from models.professor import Professor
from services.auth_service import (
    AuthServiceError,
    buscar_professor_por_id,
    cadastrar_professor,
)

professor_bp = Blueprint("professores", __name__, url_prefix="/api/professores")


@professor_bp.get("")
def get_professores():
    with closing(get_db_connection()) as conn:
        rows = conn.execute(
            """
            SELECT id, email, senha_hash
            FROM professores
            ORDER BY id ASC;
            """
        ).fetchall()

    professores = [Professor.from_row(row).to_dict() for row in rows]
    return jsonify(professores), 200


@professor_bp.get("/<int:professor_id>")
def get_professor(professor_id: int):
    professor = buscar_professor_por_id(professor_id)
    if professor is None:
        return jsonify({"erro": "Professor não encontrado."}), 404

    return jsonify(professor.to_dict()), 200


@professor_bp.post("")
def post_professor():
    dados = request.get_json(silent=True) or {}

    try:
        professor = cadastrar_professor(
            email=dados.get("email"),
            senha=dados.get("senha"),
        )
        return jsonify({
            "mensagem": "Professor cadastrado com sucesso.",
            "professor": professor.to_dict(),
        }), 201
    except AuthServiceError as exc:
        return jsonify({"erro": str(exc)}), 400
