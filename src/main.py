from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import create_engine

from src.features.tasks.app.usecases.create_task import CreateTask
from src.features.tasks.app.usecases.list_tasks import ListTasks
from src.features.tasks.infra.http.routes import build_tasks_router
from src.features.tasks.infra.repositories.sqlite_task_repository import (
    SQLiteTaskRepository,
)
from src.features.tasks.infra.repositories.task_model import Base

engine = create_engine("sqlite:///tasks.db")


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncGenerator[None]:
    try:
        Base.metadata.create_all(engine)
        yield
    finally:
        engine.dispose()


repository = SQLiteTaskRepository(engine)

app = FastAPI(lifespan=lifespan, openapi_url=None)
app.include_router(
    build_tasks_router(CreateTask(repository), ListTasks(repository))
)
