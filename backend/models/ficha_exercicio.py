from dataclasses import dataclass
from typing import Optional
from sqlite3 import Row

@dataclass
class FichaExercicio:
    id_ficha_treino: int
    id_exercicio: int
    series: int
    repeticoes: int
    carga: float
    descanso: Optional[float] = None
    observacoes: Optional[str] = None
    id: Optional[int] = None

    @classmethod
    def from_row(cls, row: Row) -> "FichaExercicio":
        return cls(
            id=row["id"],
            id_ficha_treino=row["id_ficha_treino"],
            id_exercicio=row["id_exercicio"],
            series=row["series"],
            repeticoes=row["repeticoes"],
            carga=row["carga"],
            descanso=row["descanso"],
            observacoes=row["observacoes"]
        )

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "id_ficha_treino": self.id_ficha_treino,
            "id_exercicio": self.id_exercicio,
            "series": self.series,
            "repeticoes": self.repeticoes,
            "carga": self.carga,
            "descanso": self.descanso,
            "observacoes": self.observacoes
        }
