from dataclasses import dataclass
from typing import Optional
from sqlite3 import Row


@dataclass
class FichaTreino:
    aluno_id: int
    nome: str
    dia_semana: str
    observacoes: Optional[str] = None
    conteudo: Optional[str] = None
    id: Optional[int] = None

    @classmethod
    def from_row(cls, row: Row) -> "FichaTreino":
        return cls(
            id=row["id"],
            aluno_id=row["aluno_id"],
            nome=row["nome"],
            dia_semana=row["dia_semana"],
            observacoes=row["observacoes"],
            conteudo=row["conteudo"]
        )

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "aluno_id": self.aluno_id,
            "nome": self.nome,
            "dia_semana": self.dia_semana,
            "observacoes": self.observacoes,
            "conteudo": self.conteudo
        }