import sqlite3
from pathlib import Path
from contextlib import closing

import os

project_root = Path(__file__).parent.parent.parent

DATABASE_DIR = project_root / "database"

DB_PATH = Path(
    os.getenv("DATABASE_PATH", str(DATABASE_DIR / "academia.db"))
)

SCHEMA_PATH = DATABASE_DIR / "schema.sql"

def get_db_connection() -> sqlite3.Connection:
    """Abre e retorna uma conexão configurada com o banco SQLite."""
    DATABASE_DIR.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def init_db() -> None:
    """Cria as tabelas e aplica pequenas migrações necessárias."""
    if not SCHEMA_PATH.exists():
        print(
            f"[AVISO] schema.sql não encontrado em {SCHEMA_PATH}. "
            "Pulando criação automática."
        )
        return

    sql_script = SCHEMA_PATH.read_text(encoding="utf-8").strip()

    if not sql_script:
        print("[AVISO] schema.sql está vazio.")
        return

    with closing(get_db_connection()) as conn:
        # Cria as tabelas que ainda não existem.
        conn.executescript(sql_script)

        # Verifica as colunas existentes na tabela fichas_treino.
        colunas = conn.execute(
            "PRAGMA table_info(fichas_treino);"
        ).fetchall()

        nomes_colunas = [coluna["name"] for coluna in colunas]

        # Adiciona conteudo somente se a coluna ainda não existir.
        if "conteudo" not in nomes_colunas:
            conn.execute(
                "ALTER TABLE fichas_treino ADD COLUMN conteudo TEXT;"
            )
            print("[OK] Coluna 'conteudo' adicionada à tabela fichas_treino.")

        conn.commit()

    print(f"[OK] Banco conectado e schema aplicado em: {DB_PATH}")