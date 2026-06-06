from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from typing import List
import os

app = FastAPI()

# In-memory "database" for simplicity (resets when server restarts)
tasks_db = []
task_id_counter = 1

# Data model for incoming tasks
class Task(BaseModel):
    id: int | None = None
    title: str
    completed: bool = False

# 1. Route to serve the Front-End HTML page
@app.get("/", response_class=HTMLResponse)
def read_root():
    # Looks inside the templates folder for index.html
    with open(os.path.join("templates", "index.html"), "r") as f:
        return f.read()

# 2. API: Get all tasks
@app.get("/api/tasks", response_model=List[Task])
def get_tasks():
    return tasks_db

# 3. API: Add a new task
@app.post("/api/tasks", response_model=Task)
def create_task(task: Task):
    global task_id_counter
    task.id = task_id_counter
    tasks_db.append(task)
    task_id_counter += 1
    return task

# 4. API: Delete a task
@app.delete("/api/tasks/{task_id}")
def delete_task(task_id: int):
    global tasks_db
    for task in tasks_db:
        if task.id == task_id:
            tasks_db.remove(task)
            return {"message": "Task deleted successfully"}
    raise HTTPException(status_code=404, detail="Task not found")