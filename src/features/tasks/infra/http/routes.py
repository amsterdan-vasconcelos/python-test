from fastapi import APIRouter, HTTPException, status

from src.features.tasks.app.usecases.create_task import CreateTask
from src.features.tasks.app.usecases.list_tasks import ListTasks
from src.features.tasks.infra.http.schemas import CreateTaskRequest, TaskResponse


def build_tasks_router(
    create_task: CreateTask,
    list_tasks: ListTasks,
) -> APIRouter:
    router = APIRouter(prefix="/tasks")

    @router.post("", status_code=status.HTTP_201_CREATED)
    def create(payload: CreateTaskRequest) -> TaskResponse:
        try:
            task = create_task.execute(payload.title)
        except ValueError as error:
            raise HTTPException(status_code=422, detail=str(error)) from error

        return TaskResponse(id=task.id, title=task.title)

    @router.get("")
    def list_all() -> list[TaskResponse]:
        return [
            TaskResponse(id=task.id, title=task.title)
            for task in list_tasks.execute()
        ]

    return router
