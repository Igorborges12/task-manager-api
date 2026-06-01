from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI(
    title="📝 Task Manager API",
    description="API REST para gerenciamento de tarefas (CRUD completo) usando FastAPI",
    version="1.0.0"
)

# "Banco de dados" em memória
tasks = []
task_id_counter = 1


# ======== MODELS ========

class Task(BaseModel):
    id: int
    title: str
    description: str
    completed: bool


class TaskCreate(BaseModel):
    title: str
    description: str


class TaskUpdate(BaseModel):
    title: str
    description: str
    completed: bool


# ======== ROUTES ========

@app.get("/")
def root():
    return {"message": "🚀 Task Manager API está rodando"}


@app.post("/tasks", response_model=Task, status_code=201)
def create_task(task: TaskCreate):
    global task_id_counter

    new_task = Task(
        id=task_id_counter,
        title=task.title,
        description=task.description,
        completed=False
    )

    task_id_counter += 1
    tasks.append(new_task)

    return new_task


@app.get("/tasks", response_model=List[Task])
def list_tasks():
    return tasks


@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            return task

    raise HTTPException(status_code=404, detail="Task not found")


@app.put("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, updated_task: TaskUpdate):
    for index, task in enumerate(tasks):
        if task.id == task_id:
            updated = Task(
                id=task.id,
                title=updated_task.title,
                description=updated_task.description,
                completed=updated_task.completed
            )
            tasks[index] = updated
            return updated

    raise HTTPException(status_code=404, detail="Task not found")


@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):
    for index, task in enumerate(tasks):
        if task.id == task_id:
            tasks.pop(index)
            return

    raise HTTPException(status_code=404, detail="Task not found")