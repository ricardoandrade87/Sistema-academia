from contextlib import closing
from datetime import date
from typing import List, Optional

from config.database import get_db_connection
from models.aluno import Aluno


class AlunoServiceError(Exception):
    """Erro de regra de negócio ou validação no serviço de aluno."""


def _validar_e_normalizar_dados(
    nome: str,
    data_nascimento: str,
    peso: Optional[float] = None,
    altura: Optional[float] = None,
    telefone: Optional[str] = None,
    data_cadastro: Optional[str] = None,
    exigir_campos_obrigatorios: bool = True,
) -> dict:
    nome_limpo = (nome or "").strip() if nome is not None else ""
    nascimento_limpo = (data_nascimento or "").strip() if data_nascimento is not None else ""
    telefone_limpo = (telefone or "").strip() if telefone is not None else ""
    telefone_final = telefone_limpo or None

    if exigir_campos_obrigatorios:
        if not nome_limpo:
            raise AlunoServiceError("O campo 'nome' é obrigatório.")
        if not nascimento_limpo:
            raise AlunoServiceError("O campo 'data_nascimento' é obrigatório.")

    peso_convertido: Optional[float] = None
    if peso is not None and str(peso).strip() != "":
        try:
            peso_convertido = float(peso)
        except (ValueError, TypeError) as exc:
            raise AlunoServiceError("Peso inválido. Informe um valor numérico.") from exc
        if peso_convertido <= 0:
            raise AlunoServiceError("Peso inválido. Informe um valor válido.")

    altura_convertida: Optional[float] = None
    if altura is not None and str(altura).strip() != "":
        try:
            altura_convertida = float(altura)
        except (ValueError, TypeError) as exc:
            raise AlunoServiceError("Altura inválida. Informe um valor numérico.") from exc
        if altura_convertida <= 0:
            raise AlunoServiceError("Altura inválida. Informe um valor válido.")

    cadastro_final = (
        (data_cadastro or "").strip()
        if data_cadastro is not None and str(data_cadastro).strip() != ""
        else date.today().isoformat()
    )

    return {
        "nome": nome_limpo,
        "data_nascimento": nascimento_limpo,
        "peso": peso_convertido,
        "altura": altura_convertida,
        "telefone": telefone_final,
        "data_cadastro": cadastro_final,
    }


def cadastrar_aluno(
    nome: str,
    data_nascimento: str,
    peso: Optional[float] = None,
    altura: Optional[float] = None,
    telefone: Optional[str] = None,
    data_cadastro: Optional[str] = None,
) -> Aluno:
    dados = _validar_e_normalizar_dados(
        nome=nome,
        data_nascimento=data_nascimento,
        peso=peso,
        altura=altura,
        telefone=telefone,
        data_cadastro=data_cadastro,
        exigir_campos_obrigatorios=True,
    )

    with closing(get_db_connection()) as conn:
        cursor = conn.execute(
            """
            INSERT INTO alunos (nome, data_nascimento, peso, altura, telefone, data_cadastro)
            VALUES (?, ?, ?, ?, ?, ?);
            """,
            (
                dados["nome"],
                dados["data_nascimento"],
                dados["peso"],
                dados["altura"],
                dados["telefone"],
                dados["data_cadastro"],
            ),
        )
        conn.commit()
        novo_id = cursor.lastrowid

        row = conn.execute(
            """
            SELECT id, nome, data_nascimento, peso, altura, telefone, data_cadastro
            FROM alunos
            WHERE id = ?;
            """,
            (novo_id,),
        ).fetchone()

    if row is None:
        raise AlunoServiceError("Não foi possível recuperar o aluno cadastrado.")

    return Aluno.from_row(row)


def listar_alunos() -> List[Aluno]:
    with closing(get_db_connection()) as conn:
        rows = conn.execute(
            """
            SELECT id, nome, data_nascimento, peso, altura, telefone, data_cadastro
            FROM alunos
            ORDER BY nome ASC, id ASC;
            """
        ).fetchall()

    return [Aluno.from_row(row) for row in rows]


def buscar_aluno_por_id(aluno_id: int) -> Aluno:
    with closing(get_db_connection()) as conn:
        row = conn.execute(
            """
            SELECT id, nome, data_nascimento, peso, altura, telefone, data_cadastro
            FROM alunos
            WHERE id = ?;
            """,
            (aluno_id,),
        ).fetchone()

    if row is None:
        raise AlunoServiceError(f"Aluno com ID {aluno_id} não encontrado.")

    return Aluno.from_row(row)



def patch_atualizar_aluno(aluno_id: int, dados: dict) -> Aluno:
    if not isinstance(dados, dict) or not dados:
        raise AlunoServiceError("Informe pelo menos um campo para atualizar.")

    campos_permitidos = {
        "nome",
        "data_nascimento",
        "peso",
        "altura",
        "telefone",
    }

    # Ignora campos que não fazem parte da atualização permitida.
    dados = {
        campo: valor
        for campo, valor in dados.items()
        if campo in campos_permitidos
    }

    if not dados:
        raise AlunoServiceError("Nenhum campo válido foi informado.")

    with closing(get_db_connection()) as conn:
        aluno_atual = conn.execute(
            """
            SELECT id, nome, data_nascimento, peso, altura, telefone, data_cadastro
            FROM alunos
            WHERE id = ?;
            """,
            (aluno_id,),
        ).fetchone()

        if aluno_atual is None:
            raise AlunoServiceError(
                f"Aluno com ID {aluno_id} não encontrado."
            )

        # Mantém os valores atuais dos campos não enviados.
        dados_completos = {
            "nome": aluno_atual["nome"],
            "data_nascimento": aluno_atual["data_nascimento"],
            "peso": aluno_atual["peso"],
            "altura": aluno_atual["altura"],
            "telefone": aluno_atual["telefone"],
            "data_cadastro": aluno_atual["data_cadastro"],
        }

        dados_completos.update(dados)

        dados_normalizados = _validar_e_normalizar_dados(
            nome=dados_completos["nome"],
            data_nascimento=dados_completos["data_nascimento"],
            peso=dados_completos["peso"],
            altura=dados_completos["altura"],
            telefone=dados_completos["telefone"],
            data_cadastro=dados_completos["data_cadastro"],
            exigir_campos_obrigatorios=True,
        )

        # Atualiza somente os campos que foram enviados.
        campos_sql = {
            "nome": dados_normalizados["nome"],
            "data_nascimento": dados_normalizados["data_nascimento"],
            "peso": dados_normalizados["peso"],
            "altura": dados_normalizados["altura"],
            "telefone": dados_normalizados["telefone"],
        }

        campos_atualizar = [
            campo for campo in dados if campo in campos_permitidos
        ]

        atribuicoes = ", ".join(
            f"{campo} = ?" for campo in campos_atualizar
        )

        valores = [
            campos_sql[campo] for campo in campos_atualizar
        ]

        conn.execute(
            f"UPDATE alunos SET {atribuicoes} WHERE id = ?;",
            (*valores, aluno_id),
        )
        conn.commit()

        row = conn.execute(
            """
            SELECT id, nome, data_nascimento, peso, altura, telefone, data_cadastro
            FROM alunos
            WHERE id = ?;
            """,
            (aluno_id,),
        ).fetchone()

    if row is None:
        raise AlunoServiceError(
            f"Aluno com ID {aluno_id} não encontrado."
        )

    return Aluno.from_row(row)

def remover_aluno(aluno_id: int) -> None:
    with closing(get_db_connection()) as conn:
        aluno = conn.execute(
            "SELECT id FROM alunos WHERE id = ?;",
            (aluno_id,),
        ).fetchone()

        if aluno is None:
            raise AlunoServiceError(
                f"Aluno com ID {aluno_id} não encontrado."
            )

        # Remove os exercícios associados às fichas do aluno.
        conn.execute(
            """
            DELETE FROM ficha_exercicios
            WHERE ficha_treino_id IN (
                SELECT id FROM fichas_treino WHERE aluno_id = ?
            );
            """,
            (aluno_id,),
        )

        # Remove as fichas do aluno.
        conn.execute(
            "DELETE FROM fichas_treino WHERE aluno_id = ?;",
            (aluno_id,),
        )

        # Por último, remove o aluno.
        conn.execute(
            "DELETE FROM alunos WHERE id = ?;",
            (aluno_id,),
        )

        conn.commit()
