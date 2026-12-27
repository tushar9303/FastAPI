from sqlalchemy import create_engine,Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base,session
from fastapi import FastAPI, Depends

app= FastAPI()

DATABASE_URL = "sqlite:///./temp.db"
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

class Todo(Base):
    __tablename__ = "todos"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    completed = Column(String)


Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/todos")
def create_todo(title: str, db: session = Depends(get_db)):
    todo = Todo(title=title,completed="False")
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return {"message": "Todo created successfully", 
            "Data": todo}

# Read all data

@app.get("/todos")
def get_todos(db: session = Depends(get_db)):
    todos = db.query(Todo).all()
    return {"message": "Todos retrieved successfully", "count": len(todos), "Data": todos}

@app.get("/todos/{todo_id}")
def get_todo(todo_id: int, db: session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if todo:
        return {"message": "Todo retrieved successfully", "Data": todo}
    else:
        return {"message": "Todo not found"}

    #update data

@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, title: str, completed: str, db: session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if todo:
        todo.title = title
        todo.completed = completed
        db.commit()
        return {"message": "Todo updated successfully", "Data": todo}
    else:
        return {"message": "Todo not found"}    

#delete data

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int, db: session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if todo:
        db.delete(todo)
        db.commit()
        return {"message": "Todo deleted successfully"}
    else:
        return {"message": "Todo not found"}