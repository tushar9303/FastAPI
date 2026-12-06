from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

todos = []


class Todo(BaseModel):
    id: int
    title: str
    completed: bool

@app.post("/todos")
def create_todo(todo: Todo):
    todos.append(todo)
    return {"message": "TODO added", "data": todo}

@app.get("/todos")
def get_todos():
    return {"message": "List of TODOs", "data": todos}

@app.get("/todos/{todo_id}")
def get_todo(todo_id: int):
    for todo in todos:
        if todo.id == todo_id:
            return {"message": "TODO found", "data": todo}
    return {"message": "TODO not found", "data": None}

@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, updated_todo: Todo):
    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            todos[index] = updated_todo
            return {"message": "TODO updated", "data": updated_todo}
    return {"message": "TODO not found", "data": None}

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            todos.pop(index)
            return {"message": "TODO deleted", "data": None}
    return {"message": "TODO not found", "data": None}