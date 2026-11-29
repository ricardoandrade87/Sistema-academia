from dataclasses import dataclass
from typing import Optional
from sqlite3 import Row

@dataclass
class Exercicio:
    nome: str
    descricao: Optional[str] = None
    grupo_muscular: Optional[str] = None
    id: Optional[int] = None

    @classmethod
    def from_row(cls, row: Row) -> "Exercicio":
        return cls(
            id=row["id"],
            nome=row["nome"],
            descricao=row["descricao"],
            grupo_muscular=row["grupo_muscular"]
        )

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "nome": self.nome,
            "descricao": self.descricao,
            "grupo_muscular": self.grupo_muscular
        }