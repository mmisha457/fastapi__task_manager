from pydantic import BaseModel


class STaskadd(BaseModel):
    name: str
    description: str | None = None


class STask(STaskadd):
    id: int


class STaskId(BaseModel):
    ok: bool = True
    task_id: int