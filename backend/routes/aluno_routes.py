import sqlite3
from flask import Blueprint, jsonify, request

from services.aluno_service import (
    AlunoServiceError,
    atualizar_aluno,
    buscar_aluno_por_id,
    criar_aluno,
    listar_alunos,
    remover_aluno,
)

aluno_bp = Blueprint("alunos", __name__, url_prefix="/api/alunos")


@aluno_bp.get("")
def get_alunos():
    try:
        alunos = listar_alunos()
        return jsonify([aluno.to_dict() for aluno in alunos]), 200
    except AlunoServiceError as exc:
        return jsonify({"erro": str(exc)}), 400


@aluno_bp.get("/<int:aluno_id>")
def get_aluno(aluno_id: int):
    try:
        aluno = buscar_aluno_por_id(aluno_id)
        return jsonify(aluno.to_dict()), 200
    except AlunoServiceError as exc:
        return jsonify({"erro": str(exc)}), 404


@aluno_bp.post("")
def post_aluno():
    dados = request.get_json(silent=True) or {}

    try:
        aluno = criar_aluno(
            nome=dados.get("nome"),
            data_nascimento=dados.get("data_nascimento"),
            peso=dados.get("peso"),
            altura=dados.get("altura"),
            telefone=dados.get("telefone"),
            data_cadastro=dados.get("data_cadastro"),
        )
        return jsonify({
            "mensagem": "Aluno cadastrado com sucesso.",
            "aluno": aluno.to_dict(),
        }), 201
    except AlunoServiceError as exc:
        return jsonify({"erro": str(exc)}), 400


@aluno_bp.put("/<int:aluno_id>")
def put_aluno(aluno_id: int):
    dados = request.get_json(silent=True) or {}

    try:
        aluno = atualizar_aluno(
            aluno_id=aluno_id,
            nome=dados.get("nome"),
            data_nascimento=dados.get("data_nascimento"),
            peso=dados.get("peso"),
            altura=dados.get("altura"),
            telefone=dados.get("telefone"),
        )
        return jsonify({
            "mensagem": "Aluno atualizado com sucesso.",
            "aluno": aluno.to_dict(),
        }), 200
    except AlunoServiceError as exc:
        mensagem = str(exc)
        status = 404 if "não encontrado" in mensagem.lower() else 400
        return jsonify({"erro": mensagem}), status


@aluno_bp.delete("/<int:aluno_id>")
def delete_aluno(aluno_id: int):
    try:
        remover_aluno(aluno_id)
        return jsonify({"mensagem": "Aluno removido com sucesso."}), 200
    except AlunoServiceError as exc:
        return jsonify({"erro": str(exc)}), 404
    except sqlite3.IntegrityError:
        return jsonify({
            "erro": "Não é possível remover o aluno pois existem fichas de treino vinculadas a ele."
        }), 409
