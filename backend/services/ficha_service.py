import sqlite3
from contextlib import closing
from typing import List, Optional

from config.database import get_db_connection
from models.exercicio import Exercicio
from models.ficha_exercicio import FichaExercicio
from models.ficha_treino import FichaTreino


class FichaServiceError(Exception):
    """Erro de regra de negócio ou validação no serviço de fichas."""


def _garantir_aluno_existe(conn: sqlite3.Connection, aluno_id: int) -> None:
    row = conn.execute("SELECT id FROM alunos WHERE id = ?;", (aluno_id,)).fetchone()
    if row is None:
        raise FichaServiceError("Aluno não encontrado.")


def _garantir_ficha_existe(conn: sqlite3.Connection, ficha_id: int) -> FichaTreino:
    row = conn.execute(
        """
        SELECT id, aluno_id, nome, dia_semana, observacoes, conteudo
        FROM fichas_treino
        WHERE id = ?;
        """,
        (ficha_id,),
    ).fetchone()
    if row is None:
        raise FichaServiceError("Ficha de treino não encontrada.")
    return FichaTreino.from_row(row)


def _garantir_exercicio_existe(conn: sqlite3.Connection, exercicio_id: int) -> Exercicio:
    row = conn.execute(
        """
        SELECT id, nome, grupo_muscular, descricao
        FROM exercicios
        WHERE id = ?;
        """,
        (exercicio_id,),
    ).fetchone()
    if row is None:
        raise FichaServiceError("Exercício não encontrado.")
    return Exercicio.from_row(row)


def criar_ficha(
    aluno_id: int,
    nome: str,
    dia_semana: str,
    conteudo: Optional[str] = None,
    observacoes: Optional[str] = None,
) -> FichaTreino:
    nome_limpo = (nome or "").strip()
    dia_limpo = (dia_semana or "").strip()
    conteudo_limpo = (conteudo or "").strip()
    obs_limpa = (observacoes or "").strip() if observacoes is not None else ""
    obs_final = obs_limpa or None

    if not nome_limpo:
        raise FichaServiceError("O nome da ficha é obrigatório.")
    if not dia_limpo:
        raise FichaServiceError("O dia da semana é obrigatório.")
    if not conteudo_limpo:
        raise FichaServiceError("O conteúdo da ficha é obrigatório.")

    try:
        with closing(get_db_connection()) as conn:
            _garantir_aluno_existe(conn, aluno_id)

            cursor = conn.execute(
                """
                INSERT INTO fichas_treino (aluno_id, nome, dia_semana, observacoes, conteudo)
                VALUES (?, ?, ?, ?, ?);
                """,
                (aluno_id, nome_limpo, dia_limpo, obs_final, conteudo_limpo),
            )
            conn.commit()
            novo_id = cursor.lastrowid

            row = conn.execute(
                """
                SELECT id, aluno_id, nome, dia_semana, observacoes, conteudo
                FROM fichas_treino
                WHERE id = ?;
                """,
                (novo_id,),
            ).fetchone()

            if row is None:
                raise FichaServiceError("Não foi possível recuperar a ficha criada.")

            return FichaTreino.from_row(row)
    except sqlite3.IntegrityError as exc:
        raise FichaServiceError(
            "Já existe uma ficha cadastrada para este aluno nesse dia da semana."
        ) from exc


def listar_fichas_por_aluno(aluno_id: int) -> List[FichaTreino]:
    with closing(get_db_connection()) as conn:
        _garantir_aluno_existe(conn, aluno_id)
        rows = conn.execute(
            """
            SELECT id, aluno_id, nome, dia_semana, observacoes, conteudo
            FROM fichas_treino
            WHERE aluno_id = ?
            ORDER BY id ASC;
            """,
            (aluno_id,),
        ).fetchall()

    return [FichaTreino.from_row(row) for row in rows]


def listar_todas_as_fichas() -> List[dict]:
    with closing(get_db_connection()) as conn:
        rows = conn.execute(
            """
            SELECT
                f.id,
                f.aluno_id,
                f.nome,
                f.dia_semana,
                f.observacoes,
                a.nome AS aluno_nome,
                a.data_cadastro
            FROM fichas_treino f
            INNER JOIN alunos a ON a.id = f.aluno_id
            ORDER BY f.id DESC;
            """
        ).fetchall()

    return [dict(row) for row in rows]

def buscar_ficha_por_id(ficha_id: int) -> FichaTreino:
    with closing(get_db_connection()) as conn:
        return _garantir_ficha_existe(conn, ficha_id)


def atualizar_ficha(
    ficha_id: int,
    nome: str,
    dia_semana: str,
    observacoes: Optional[str] = None,
    conteudo: Optional[str] = None,
) -> FichaTreino:
    nome_limpo = (nome or "").strip()
    dia_limpo = (dia_semana or "").strip()
    obs_limpa = (observacoes or "").strip() if observacoes is not None else ""
    obs_final = obs_limpa or None
    conteudo_final = (conteudo or "").strip() if conteudo is not None else None

    if not nome_limpo:
        raise FichaServiceError("O nome da ficha é obrigatório.")
    if not dia_limpo:
        raise FichaServiceError("O dia da semana é obrigatório.")

    try:
        with closing(get_db_connection()) as conn:
            _garantir_ficha_existe(conn, ficha_id)

            ficha_atual = _garantir_ficha_existe(conn, ficha_id)
            
            if conteudo is None:
                 conteudo_final = ficha_atual.conteudo
            else:
                conteudo_final = conteudo.strip()
            
                if not conteudo_final:
                    raise FichaServiceError("O conteúdo da ficha é obrigatório.")

            conn.execute(
                """
                UPDATE fichas_treino
                SET nome = ?, dia_semana = ?, observacoes = ?, conteudo = ?
                WHERE id = ?;
                """,
                (nome_limpo, dia_limpo, obs_final, conteudo_final, ficha_id),
            )
            conn.commit()

            row = conn.execute(
                """
                SELECT id, aluno_id, nome, dia_semana, observacoes, conteudo
                FROM fichas_treino
                WHERE id = ?;
                """,
                (ficha_id,),
            ).fetchone()

            if row is None:
                raise FichaServiceError("Ficha não encontrada após atualização.")

            return FichaTreino.from_row(row)
    except sqlite3.IntegrityError as exc:
        raise FichaServiceError(
            "Conflito ao atualizar ficha: já existe ficha nesse dia da semana para o aluno."
        ) from exc


def remover_ficha(ficha_id: int) -> None:
    with closing(get_db_connection()) as conn:
        _garantir_ficha_existe(conn, ficha_id)
        conn.execute("DELETE FROM ficha_exercicios WHERE ficha_treino_id = ?;", (ficha_id,))
        conn.execute("DELETE FROM fichas_treino WHERE id = ?;", (ficha_id,))
        conn.commit()


def adicionar_exercicio_a_ficha(
    ficha_treino_id: int,
    exercicio_id: int,
    series: int,
    repeticoes: str,
    ordem: int,
    carga: Optional[float] = None,
    descanso: Optional[int] = None,
) -> FichaExercicio:
    repeticoes_limpa = (repeticoes or "").strip()

    if series is None or int(series) <= 0:
        raise FichaServiceError("O número de séries deve ser maior que zero.")
    if not repeticoes_limpa:
        raise FichaServiceError("A quantidade de repetições é obrigatória.")
    if ordem is None or int(ordem) <= 0:
        raise FichaServiceError("A ordem do exercício deve ser maior que zero.")

    carga_final: Optional[float] = None
    if carga is not None and str(carga).strip() != "":
        carga_final = float(carga)
        if carga_final < 0:
            raise FichaServiceError("A carga não pode ser negativa.")

    descanso_final: Optional[int] = None
    if descanso is not None and str(descanso).strip() != "":
        descanso_final = int(descanso)
        if descanso_final < 0:
            raise FichaServiceError("O tempo de descanso não pode ser negativo.")

    with closing(get_db_connection()) as conn:
        _garantir_ficha_existe(conn, ficha_treino_id)
        _garantir_exercicio_existe(conn, exercicio_id)

        cursor = conn.execute(
            """
            INSERT INTO ficha_exercicios (
                ficha_treino_id, exercicio_id, series, repeticoes, carga, descanso, ordem
            )
            VALUES (?, ?, ?, ?, ?, ?, ?);
            """,
            (
                ficha_treino_id,
                exercicio_id,
                int(series),
                repeticoes_limpa,
                carga_final,
                descanso_final,
                int(ordem),
            ),
        )
        conn.commit()
        novo_id = cursor.lastrowid

        row = conn.execute(
            """
            SELECT id, ficha_treino_id, exercicio_id, series, repeticoes, carga, descanso, ordem
            FROM ficha_exercicios
            WHERE id = ?;
            """,
            (novo_id,),
        ).fetchone()

    if row is None:
        raise FichaServiceError("Não foi possível recuperar o item adicionado à ficha.")

    return FichaExercicio.from_row(row)


def listar_exercicios_da_ficha(ficha_treino_id: int) -> List[dict]:
    with closing(get_db_connection()) as conn:
        _garantir_ficha_existe(conn, ficha_treino_id)
        rows = conn.execute(
            """
            SELECT
                fe.id,
                fe.ficha_treino_id,
                fe.exercicio_id,
                e.nome AS exercicio_nome,
                e.grupo_muscular,
                fe.series,
                fe.repeticoes,
                fe.carga,
                fe.descanso,
                fe.ordem
            FROM ficha_exercicios fe
            INNER JOIN exercicios e ON e.id = fe.exercicio_id
            WHERE fe.ficha_treino_id = ?
            ORDER BY fe.ordem ASC, fe.id ASC;
            """,
            (ficha_treino_id,),
        ).fetchall()

    return [dict(row) for row in rows]


def remover_exercicio_da_ficha(ficha_exercicio_id: int) -> None:
    with closing(get_db_connection()) as conn:
        row = conn.execute(
            "SELECT id FROM ficha_exercicios WHERE id = ?;",
            (ficha_exercicio_id,),
        ).fetchone()
        if row is None:
            raise FichaServiceError("Item do exercício na ficha não encontrado.")

        conn.execute("DELETE FROM ficha_exercicios WHERE id = ?;", (ficha_exercicio_id,))
        conn.commit()