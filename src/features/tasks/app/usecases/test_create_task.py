import unittest
from unittest.mock import create_autospec
from uuid import UUID

from src.features.tasks.app.interfaces.task_repository import TaskRepository
from src.features.tasks.app.usecases.create_task import CreateTask


class TestCreateTask(unittest.TestCase):
    def setUp(self) -> None:
        self.repository = create_autospec(TaskRepository, instance=True)
        self.usecase = CreateTask(self.repository)

    def test_cria_e_armazena_tarefa(self) -> None:
        task = self.usecase.execute("Estudar Clean Architecture")

        self.assertIsInstance(task.id, UUID)
        self.assertEqual(task.title, "Estudar Clean Architecture")
        self.repository.add.assert_called_once_with(task)

    def test_titulo_invalido_impede_gravacao(self) -> None:
        with self.assertRaises(ValueError):
            self.usecase.execute("   ")

        self.repository.add.assert_not_called()
