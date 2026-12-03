from dataclasses import dataclass
from typing import Optional
from sqlite3 import Row

@dataclass
class Aluno:
    nome: str
    data_nascimento: str
    data_cadastro: str
    altura: Optional[float] = None
    peso: Optional[float] = None
    telefone: Optional[str] = None
    id: Optional[int] = None

    @classmethod
    def from_row(cls, row: Row) -> "Aluno":
        return cls(
            id=row["id"],
            nome=row["nome"],
            data_nascimento=row["data_nascimento"],
            altura=row["altura"],
            peso=row["peso"],
            data_cadastro=row["data_cadastro"],
            telefone=row["telefone"]
       
        )

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "nome": self.nome,
            "data_nascimento": self.data_nascimento,
            "altura": self.altura,
            "peso": self.peso,
            "data_cadastro": self.data_cadastro,
            "telefone": self.telefone
            
        }