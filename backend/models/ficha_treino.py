from dataclasses import dataclass
from typing import Optional
from sqlite3 import Row

@dataclass
class FichaTreino:
    id: Optional[int] = None
    nome: str
    descricao: str
    professor_id: Optional[int] = None

    @classmethod
    def from_row(cls, row: Row) -> "FichaTreino":
        return cls(
           
        )

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "nome": self.nome,
            "descricao": self.descricao,
            "professor_id": self.professor_id
        }