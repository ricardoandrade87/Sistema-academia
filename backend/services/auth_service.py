import sqlite3
from contextlib import closing
from typing import Optional
from werkzeug.security import generate_password_hash, check_password_hash
from config.database import get_db_connection
from models.professor import Professor

class AuthServiceError(Exception):
    """Erro de regra de negócio ou validação na autenticação."""

    def cadastrar_professor(email: str, senha: str) -> Professor:
        email_limpo = (email or "").strip().lower()
        senha_limpa = senha or ""

        if not email_limpo or "@" not in email_limpo:
            raise AuthServiceError("Email inválido.")

        if len(senha_limpa) < 6:
            raise AuthServiceError("A senha deve ter pelo menos 6 caracteres.")

        senha_hash = generate_password_hash(senha_limpa)

        try:
            with closing(get_db_connection()) as conn:
                cursor = conn.execute(
                    """
                    INSERT INTO professores (email, senha_hash)
                    VALUES (?, ?);
                    """,
                    (email_limpo, senha_hash),
                )
                conn.commit()
                novo_id = cursor.lastrowid

                row = conn.execute(
                    "SELECT id, email, senha_hash FROM professores WHERE id = ?;",
                    (novo_id,),
                ).fetchone()

                if row is None:
                    raise AuthServiceError("Não foi possível recuperar o professor cadastrado.")

                return Professor.from_row(row)
        except sqlite3.IntegrityError as exc:
            raise AuthServiceError("Já existe um professor cadastrado com este e-mail.") from exc

        def autenticar_professor(email: str, senha: str) -> Professor:
            email_limpo = (email or "").strip().lower()
            senha_limpa = senha or ""

            if not email_limpo or "@" not in email_limpo:
                raise AuthServiceError("Email inválido.")

            with closing(get_db_connection()) as conn:
                row = conn.execute(
                    "SELECT id, email, senha_hash FROM professores WHERE email = ?;",
                    (email_limpo,),
                ).fetchone()

                if row is None:
                    raise AuthServiceError("Email ou senha inválidos.")

                professor = Professor.from_row(row)

                if not check_password_hash(professor.senha_hash, senha_limpa):
                    raise AuthServiceError("Email ou senha inválidos.")

                return professor

            def buscar_professor_por_id(professor_id: init) -> Optional[Professor]:
                with closing(get_db_connection()) as conn:
                    row = conn.execute(
                        "SELECT id, email, senha_hash FROM professores WHERE id = ?;",
                        (professor_id,),
                    ).fetchone()

                    if row is None:
                        return None

                    return Professor.from_row(row)

            
