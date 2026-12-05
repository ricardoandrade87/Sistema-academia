from flask import Blueprint, jsonify, request

from services.ficha_service import (
    FichaServiceError,
    adicionar_exercicio_a_ficha,
    atualizar_ficha,
    buscar_ficha_por_id,
    criar_ficha,
    listar_exercicios_da_ficha,
    listar_fichas_por_aluno,
    listar_todas_as_fichas,
    remover_exercicio_da_ficha,
    remover_ficha,
)

ficha_bp = Blueprint("fichas", __name__, url_prefix="/api/fichas")


def _status_por_erro(mensagem: str, padrao: int = 400) -> int:
    texto = mensagem.lower()
    if "não encontrad" in texto:
        return 404
    if "já existe" in texto or "conflito" in texto:
        return 409
    return padrao


@ficha_bp.post("")
def post_ficha():
    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({"erro": "O corpo da requisição deve ser um objeto JSON."}), 400

    try:
        ficha = criar_ficha(
            aluno_id=dados.get("aluno_id"),
            nome=dados.get("nome"),
            dia_semana=dados.get("dia_semana"),
            conteudo=dados.get("conteudo"),
            observacoes=dados.get("observacoes"),
        )
        return jsonify({
            "mensagem": "Ficha de treino criada com sucesso.",
            "ficha": ficha.to_dict(),
        }), 201
    except (FichaServiceError, TypeError, ValueError) as exc:
        mensagem = str(exc)
        return jsonify({"erro": mensagem}), _status_por_erro(mensagem, 400)

@ficha_bp.get("")
def get_todas_fichas():
    fichas = listar_todas_as_fichas()
    return jsonify(fichas), 200

@ficha_bp.get("/aluno/<int:aluno_id>")
def get_fichas_aluno(aluno_id: int):
    try:
        fichas = listar_fichas_por_aluno(aluno_id)
        return jsonify([ficha.to_dict() for ficha in fichas]), 200
    except FichaServiceError as exc:
        return jsonify({"erro": str(exc)}), _status_por_erro(str(exc), 400)


@ficha_bp.get("/<int:ficha_id>")
def get_ficha(ficha_id: int):
    try:
        ficha = buscar_ficha_por_id(ficha_id)
        return jsonify(ficha.to_dict()), 200
    except FichaServiceError as exc:
        return jsonify({"erro": str(exc)}), _status_por_erro(str(exc), 404)


@ficha_bp.put("/<int:ficha_id>")
def put_ficha(ficha_id: int):
    dados = request.get_json(silent=True) or {}

    try:
        ficha = atualizar_ficha(
            ficha_id=ficha_id,
            nome=dados.get("nome"),
            dia_semana=dados.get("dia_semana"),
            conteudo=dados.get("conteudo"),
            observacoes=dados.get("observacoes"),
        )
        return jsonify({
            "mensagem": "Ficha de treino atualizada com sucesso.",
            "ficha": ficha.to_dict(),
        }), 200
    except (FichaServiceError, TypeError, ValueError) as exc:
        mensagem = str(exc)
        return jsonify({"erro": mensagem}), _status_por_erro(mensagem, 400)


@ficha_bp.delete("/<int:ficha_id>")
def delete_ficha(ficha_id: int):
    try:
        remover_ficha(ficha_id)
        return jsonify({"mensagem": "Ficha de treino removida com sucesso."}), 200
    except FichaServiceError as exc:
        return jsonify({"erro": str(exc)}), _status_por_erro(str(exc), 404)


@ficha_bp.get("/<int:ficha_id>/exercicios")
def get_exercicios_ficha(ficha_id: int):
    try:
        itens = listar_exercicios_da_ficha(ficha_id)
        return jsonify(itens), 200
    except FichaServiceError as exc:
        return jsonify({"erro": str(exc)}), _status_por_erro(str(exc), 404)


@ficha_bp.post("/<int:ficha_id>/exercicios")
def post_exercicio_ficha(ficha_id: int):
    dados = request.get_json(silent=True) or {}

    try:
        item = adicionar_exercicio_a_ficha(
            ficha_treino_id=ficha_id,
            exercicio_id=dados.get("exercicio_id"),
            series=dados.get("series"),
            repeticoes=dados.get("repeticoes"),
            ordem=dados.get("ordem"),
            carga=dados.get("carga"),
            descanso=dados.get("descanso"),
        )
        return jsonify({
            "mensagem": "Exercício adicionado à ficha com sucesso.",
            "item": item.to_dict(),
        }), 201
    except (FichaServiceError, TypeError, ValueError) as exc:
        mensagem = str(exc)
        return jsonify({"erro": mensagem}), _status_por_erro(mensagem, 400)


@ficha_bp.delete("/exercicios/<int:ficha_exercicio_id>")
def delete_exercicio_ficha(ficha_exercicio_id: int):
    try:
        remover_exercicio_da_ficha(ficha_exercicio_id)
        return jsonify({"mensagem": "Exercício removido da ficha com sucesso."}), 200
    except FichaServiceError as exc:
        return jsonify({"erro": str(exc)}), _status_por_erro(str(exc), 404)