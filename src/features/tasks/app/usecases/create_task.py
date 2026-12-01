from uuid import uuid4

from src.features.tasks.app.interfaces.task_repository import TaskRepository
from src.features.tasks.domain.task import Task


class CreateTask:
    def __init__(self, repository: TaskRepository) -> None:
        self.repository = repository

    def execute(self, title: str) -> Task:
        task = Task(id=uuid4(), title=title)
        self.repository.add(task)
        return task
