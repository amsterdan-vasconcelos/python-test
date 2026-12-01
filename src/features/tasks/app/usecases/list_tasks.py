from src.features.tasks.app.interfaces.task_repository import TaskRepository
from src.features.tasks.domain.task import Task


class ListTasks:
    def __init__(self, repository: TaskRepository) -> None:
        self.repository = repository

    def execute(self) -> list[Task]:
        return self.repository.list_all()
