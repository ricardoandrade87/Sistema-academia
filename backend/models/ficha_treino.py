from dataclasses import dataclass
from typing import Optional
from sqlite3 import Row

@dataclass
class FichaTreino:
    id_aluno: int
    nome: str
    dia_semana: str
    observacoes: Optional[str] = None
    id: Optional[int] = None

    @classmethod
    def from_row(cls, row: Row) -> "FichaTreino":
        return cls(
            id=row["id"],
            id_aluno=row["id_aluno"],
            nome=row["nome"],
            dia_semana=row["dia_semana"],
            observacoes=row["observacoes"]
        )

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "id_aluno": self.id_aluno,
            "nome": self.nome,
            "dia_semana": self.dia_semana,
            "observacoes": self.observacoes
        }
