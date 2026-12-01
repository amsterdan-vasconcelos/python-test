from typing import Protocol

from src.features.tasks.domain.task import Task


class TaskRepository(Protocol):
    def add(self, task: Task) -> None:
        """Armazena uma tarefa já criada."""
        ...

    def list_all(self) -> list[Task]:
        """Retorna todas as tarefas ou uma lista vazia."""
        ...
