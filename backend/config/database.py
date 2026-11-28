import sqlite3
from pathlib import Path
from contextlib import closing

project_root = Path(__file__).parent.parent.parent
DATABASE_DIR = project_root / "database"
DB_PATH = DATABASE_DIR / "academia.db"
SCHEMA_PATH = DATABASE_DIR / "schema.sql"

def get_db_connection() -> sqlite3.Connection:
    """Abre e retorna uma conexão configurada com o banco SQLite."""
    DATABASE_DIR.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def init_db() -> None:
    """Executa o schema.sql para criar ou atualizar as tabelas."""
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
        conn.executescript(sql_script)
        conn.commit()
    print(f"[OK] Banco conectado e schema aplicado em: {DB_PATH}")
