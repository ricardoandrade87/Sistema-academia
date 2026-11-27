import sqlite3
from contextlib import closing
from typing import List, Optional

from flask import Blueprint, jsonify, request

from config.database import get_db_connection
from models.exercicio import Exercicio

exercicio_bp = Blueprint("exercicios", __name__, url_prefix="/api/exercicios")


class ExercicioError(Exception):
    """Erro de validação ou regra de negócio no catálogo de exercícios."""


def _listar_exercicios(grupo_muscular: Optional[str] = None) -> List[Exercicio]:
    grupo_limpo = (grupo_muscular or "").strip()

    with closing(get_db_connection()) as conn:
        if grupo_limpo:
            rows = conn.execute(
                """
                SELECT id, nome, grupo_muscular, descricao
                FROM exercicios
                WHERE LOWER(TRIM(COALESCE(grupo_muscular, ''))) = LOWER(?)
                ORDER BY nome ASC, id ASC;
                """,
                (grupo_limpo,),
            ).fetchall()
        else:
            rows = conn.execute(
                """
                SELECT id, nome, grupo_muscular, descricao
                FROM exercicios
                ORDER BY nome ASC, id ASC;
                """
            ).fetchall()

    return [Exercicio.from_row(row) for row in rows]


def _buscar_exercicio(exercicio_id: int) -> Exercicio:
    with closing(get_db_connection()) as conn:
        row = conn.execute(
            """
            SELECT id, nome, grupo_muscular, descricao
            FROM exercicios
            WHERE id = ?;
            """,
            (exercicio_id,),
        ).fetchone()

    if row is None:
        raise ExercicioError("Exercício não encontrado.")

    return Exercicio.from_row(row)


def _criar_exercicio(
    nome: Optional[str],
    grupo_muscular: Optional[str] = None,
    descricao: Optional[str] = None,
) -> Exercicio:
    nome_limpo = (nome or "").strip()
    grupo_limpo = (grupo_muscular or "").strip() or None
    descricao_limpa = (descricao or "").strip() or None

    if not nome_limpo:
        raise ExercicioError("O nome do exercício é obrigatório.")

    with closing(get_db_connection()) as conn:
        cursor = conn.execute(
            """
            INSERT INTO exercicios (nome, grupo_muscular, descricao)
            VALUES (?, ?, ?);
            """,
            (nome_limpo, grupo_limpo, descricao_limpa),
        )
        conn.commit()
        novo_id = cursor.lastrowid

        row = conn.execute(
            """
            SELECT id, nome, grupo_muscular, descricao
            FROM exercicios
            WHERE id = ?;
            """,
            (novo_id,),
        ).fetchone()

    if row is None:
        raise ExercicioError("Não foi possível recuperar o exercício cadastrado.")

    return Exercicio.from_row(row)


def _remover_exercicio(exercicio_id: int) -> None:
    _buscar_exercicio(exercicio_id)

    with closing(get_db_connection()) as conn:
        conn.execute("DELETE FROM exercicios WHERE id = ?;", (exercicio_id,))
        conn.commit()


@exercicio_bp.get("")
def get_exercicios():
    grupo = request.args.get("grupo_muscular")
    exercicios = _listar_exercicios(grupo_muscular=grupo)
    return jsonify([ex.to_dict() for ex in exercicios]), 200


@exercicio_bp.get("/<int:exercicio_id>")
def get_exercicio(exercicio_id: int):
    try:
        exercicio = _buscar_exercicio(exercicio_id)
        return jsonify(exercicio.to_dict()), 200
    except ExercicioError as exc:
        return jsonify({"erro": str(exc)}), 404


@exercicio_bp.post("")
def post_exercicio():
    dados = request.get_json(silent=True) or {}

    try:
        exercicio = _criar_exercicio(
            nome=dados.get("nome"),
            grupo_muscular=dados.get("grupo_muscular"),
            descricao=dados.get("descricao"),
        )
        return jsonify({
            "mensagem": "Exercício cadastrado com sucesso.",
            "exercicio": exercicio.to_dict(),
        }), 201
    except ExercicioError as exc:
        return jsonify({"erro": str(exc)}), 400


@exercicio_bp.delete("/<int:exercicio_id>")
def delete_exercicio(exercicio_id: int):
    try:
        _remover_exercicio(exercicio_id)
        return jsonify({"mensagem": "Exercício removido com sucesso."}), 200
    except ExercicioError as exc:
        return jsonify({"erro": str(exc)}), 404
    except sqlite3.IntegrityError:
        return jsonify({
            "erro": "Não é possível remover o exercício pois ele está vinculado a uma ou mais fichas."
        }), 409
