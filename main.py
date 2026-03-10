from fastapi import FastAPI
from fastapi.responses import JSONResponse
from models import Task
from schemas import TaskCreate, TaskUpdate
from database import tasks, task_id_counter

app = FastAPI()


@app.post("/tasks")
def create_task(task: TaskCreate):
    global task_id_counter
    new_task = Task(id=task_id_counter, **task.dict())
    tasks.append(new_task)
    task_id_counter += 1
    return new_task


@app.get("/tasks")
def get_tasks():
    return tasks


@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            return task
    return JSONResponse(
        status_code=404,
        content={"message": "Task not found"}
    )


@app.put("/tasks/{task_id}")
def update_task(task_id: int, task_update: TaskUpdate):
    for task in tasks:
        if task.id == task_id:
            task.title = task_update.title
            task.description = task_update.description
            return task
    return JSONResponse(
        status_code=404,
        content={"message": "Task not found"}
    )


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            tasks.remove(task)
            return {"message": "Task deleted"}
    return JSONResponse(
        status_code=404,
        content={"message": "Task not found"}
    )