import unittest
from uuid import uuid4

from src.features.tasks.domain.task import Task


class TestTask(unittest.TestCase):
    def test_cria_tarefa_com_titulo_valido(self) -> None:
        task_id = uuid4()

        task = Task(id=task_id, title="Estudar Clean Architecture")

        self.assertEqual(task.id, task_id)
        self.assertEqual(task.title, "Estudar Clean Architecture")

    def test_rejeita_titulo_em_branco(self) -> None:
        for title in ("", "   "):
            with self.subTest(title=title), self.assertRaises(ValueError):
                Task(id=uuid4(), title=title)
