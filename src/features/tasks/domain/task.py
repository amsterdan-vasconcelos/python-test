from dataclasses import dataclass
from uuid import UUID


@dataclass
class Task:
    id: UUID
    title: str

    def __post_init__(self) -> None:
        if not self.title.strip():
            raise ValueError("O título da tarefa não pode estar vazio.")
