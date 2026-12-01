import unittest
from unittest.mock import create_autospec
from uuid import uuid4

from src.features.tasks.app.interfaces.task_repository import TaskRepository
from src.features.tasks.app.usecases.list_tasks import ListTasks
from src.features.tasks.domain.task import Task


class TestListTasks(unittest.TestCase):
    def setUp(self) -> None:
        self.repository = create_autospec(TaskRepository, instance=True)
        self.usecase = ListTasks(self.repository)

    def test_retorna_tarefas_do_repositorio(self) -> None:
        tasks = [
            Task(id=uuid4(), title="Estudar Clean Architecture"),
            Task(id=uuid4(), title="Escrever testes"),
        ]
        self.repository.list_all.return_value = tasks

        self.assertEqual(self.usecase.execute(), tasks)
        self.repository.list_all.assert_called_once_with()

    def test_retorna_lista_vazia_quando_nao_ha_tarefas(self) -> None:
        self.repository.list_all.return_value = []

        self.assertEqual(self.usecase.execute(), [])
        self.repository.list_all.assert_called_once_with()
