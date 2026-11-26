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
    data_matricula: Optional[str] = None,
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
        (data_matricula or "").strip()
        if data_matricula is not None and str(data_matricula).strip() != ""
        else date.today().isoformat()
    )

    return {
        "nome": nome_limpo,
        "data_nascimento": nascimento_limpo,
        "peso": peso_convertido,
        "altura": altura_convertida,
        "telefone": telefone_final,
        "data_matricula": cadastro_final,
    }


def cadastrar_aluno(
    nome: str,
    data_nascimento: str,
    peso: Optional[float] = None,
    altura: Optional[float] = None,
    telefone: Optional[str] = None,
    data_matricula: Optional[str] = None,
) -> Aluno:
    dados = _validar_e_normalizar_dados(
        nome=nome,
        data_nascimento=data_nascimento,
        peso=peso,
        altura=altura,
        telefone=telefone,
        data_matricula=data_matricula,
        exigir_campos_obrigatorios=True,
    )

    with closing(get_db_connection()) as conn:
        cursor = conn.execute(
            """
            INSERT INTO alunos (nome, data_nascimento, peso, altura, telefone, data_matricula)
            VALUES (?, ?, ?, ?, ?, ?);
            """,
            (
                dados["nome"],
                dados["data_nascimento"],
                dados["peso"],
                dados["altura"],
                dados["telefone"],
                dados["data_matricula"],
            ),
        )
        conn.commit()
        novo_id = cursor.lastrowid

        row = conn.execute(
            """
            SELECT id, nome, data_nascimento, peso, altura, telefone, data_matricula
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
            SELECT id, nome, data_nascimento, peso, altura, telefone, data_matricula
            FROM alunos
            ORDER BY nome ASC, id ASC;
            """
        ).fetchall()

    return [Aluno.from_row(row) for row in rows]


def buscar_aluno_por_id(aluno_id: int) -> Aluno:
    with closing(get_db_connection()) as conn:
        row = conn.execute(
            """
            SELECT id, nome, data_nascimento, peso, altura, telefone, data_matricula
            FROM alunos
            WHERE id = ?;
            """,
            (aluno_id,),
        ).fetchone()

    if row is None:
        raise AlunoServiceError(f"Aluno com ID {aluno_id} não encontrado.")

    return Aluno.from_row(row)


def atualizar_aluno(
    aluno_id: int,
    nome: str,
    data_nascimento: str,
    peso: Optional[float] = None,
    altura: Optional[float] = None,
    telefone: Optional[str] = None,
    data_matricula: Optional[str] = None,
) -> Aluno:
    dados = _validar_e_normalizar_dados(
        nome=nome,
        data_nascimento=data_nascimento,
        peso=peso,
        altura=altura,
        telefone=telefone,
        data_matricula=data_matricula,
        exigir_campos_obrigatorios=True,
    )

    with closing(get_db_connection()) as conn:
        cursor = conn.execute(
            """
            UPDATE alunos
            SET nome = ?, data_nascimento = ?, peso = ?, altura = ?, telefone = ?, data_matricula = ?
            WHERE id = ?;
            """,
            (
                dados["nome"],
                dados["data_nascimento"],
                dados["peso"],
                dados["altura"],
                dados["telefone"],
                dados["data_matricula"],
                aluno_id,
            ),
        )
        conn.commit()

        if cursor.rowcount == 0:
            raise AlunoServiceError(f"Aluno com ID {aluno_id} não encontrado.")

        row = conn.execute(
            """
            SELECT id, nome, data_nascimento, peso, altura, telefone, data_matricula
            FROM alunos
            WHERE id = ?;
            """,
            (aluno_id,),
        ).fetchone()

    if row is None:
        raise AlunoServiceError(f"Aluno com ID {aluno_id} não encontrado.")

    return Aluno.from_row(row)


def remover_aluno(aluno_id: int) -> None:
    with closing(get_db_connection()) as conn:
        cursor = conn.execute("DELETE FROM alunos WHERE id = ?;", (aluno_id,))
        conn.commit()

        if cursor.rowcount == 0:
            raise AlunoServiceError(f"Aluno com ID {aluno_id} não encontrado.")
