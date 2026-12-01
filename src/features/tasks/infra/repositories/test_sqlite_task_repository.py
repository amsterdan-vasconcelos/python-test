import unittest
from uuid import uuid4

from sqlalchemy import create_engine

from src.features.tasks.domain.task import Task
from src.features.tasks.infra.repositories.sqlite_task_repository import (
    SQLiteTaskRepository,
)
from src.features.tasks.infra.repositories.task_model import Base


class TestSQLiteTaskRepository(unittest.TestCase):
    def setUp(self) -> None:
        engine = create_engine("sqlite://")
        self.addCleanup(engine.dispose)
        Base.metadata.create_all(engine)
        self.repository = SQLiteTaskRepository(engine)

    def test_armazena_e_recupera_tarefa(self) -> None:
        task = Task(id=uuid4(), title="Estudar Clean Architecture")

        self.repository.add(task)

        self.assertEqual(self.repository.list_all(), [task])

    def test_retorna_lista_vazia_quando_nao_ha_tarefas(self) -> None:
        self.assertEqual(self.repository.list_all(), [])
