from dataclasses import dataclass
from typing import Optional
from sqlite3 import Row

@dataclass
class Professor:
    email: str
    senha_hash: str
    id: Optional[int] = None

    @classmethod
    def from_row(cls, row: Row) -> "Professor":
        return cls(
            id=row["id"],
            email=row["email"],
            senha_hash=row["senha_hash"]
        )

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "email": self.email,
        }
