from dataclasses import dataclass
from typing import Optional
from sqlite3 import Row

@dataclass
class Aluno:
    nome: str
    data_nascimento: str
    altura: float
    peso: float
    data_matricula: str
    telefone: str
    id: Optional[int] = None

    @classmethod
    def from_row(cls, row: Row) -> "Aluno":
        return cls(
            id=row["id"],
            nome=row["nome"],
            data_nascimento=row["data_nascimento"],
            altura=row["altura"],
            peso=row["peso"],
            data_matricula=row["data_matricula"],
            telefone=row["telefone"]
       
        )

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "nome": self.nome,
            "data_nascimento": self.data_nascimento,
            "altura": self.altura,
            "peso": self.peso,
            "data_matricula": self.data_matricula,
            "telefone": self.telefone
            
        }
