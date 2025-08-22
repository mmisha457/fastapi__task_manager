from fastapi import APIRouter, Depends
from schemas import STaskadd, STask, STaskId
from repository import TaskRepository


router = APIRouter(prefix='/tasks',
                   tags=['Задачи'])

@router.post('')
async def add_task(task: STaskadd = Depends()) -> STaskId:
    task_id = await TaskRepository.add_task(task)
    return {'ok': True, 'task_id': task_id}

@router.get('')
async def get_tasks() -> list[STask]:
    task_id = await TaskRepository.get_tasks()
    return task_id
