from dataclasses import dataclass
from typing import Optional
from sqlite3 import Row

@dataclass
class FichaExercicio:
    ficha_treino_id: int
    exercicio_id: int
    series: int
    repeticoes: str
    ordem: int
    carga: Optional[float] = None
    descanso: Optional[int] = None
    id: Optional[int] = None
    

    @classmethod
    def from_row(cls, row: Row) -> "FichaExercicio":
        return cls(
            id=row["id"],
            ficha_treino_id=row["ficha_treino_id"],
            exercicio_id=row["exercicio_id"],
            series=row["series"],
            repeticoes=row["repeticoes"],
            carga=row["carga"],
            descanso=row["descanso"],
            ordem=row["ordem"]
        )

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "ficha_treino_id": self.ficha_treino_id,
            "exercicio_id": self.exercicio_id,
            "series": self.series,
            "repeticoes": self.repeticoes,
            "carga": self.carga,
            "descanso": self.descanso,
            "ordem": self.ordem
        }