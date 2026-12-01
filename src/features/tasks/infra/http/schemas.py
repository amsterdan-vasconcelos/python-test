from uuid import UUID

from pydantic import BaseModel


class CreateTaskRequest(BaseModel):
    title: str


class TaskResponse(BaseModel):
    id: UUID
    title: str
