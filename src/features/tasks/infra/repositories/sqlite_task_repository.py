from sqlalchemy import Engine, select
from sqlalchemy.orm import Session

from src.features.tasks.domain.task import Task
from src.features.tasks.infra.repositories.task_model import TaskModel


class SQLiteTaskRepository:
    def __init__(self, engine: Engine) -> None:
        self.engine = engine

    def add(self, task: Task) -> None:
        with Session(self.engine) as session, session.begin():
            session.add(TaskModel(id=task.id, title=task.title))

    def list_all(self) -> list[Task]:
        with Session(self.engine) as session:
            rows = session.scalars(select(TaskModel))
            return [Task(id=row.id, title=row.title) for row in rows]
