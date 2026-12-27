from sqlalchemy import create_engine,Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base,session
from fastapi import FastAPI, Depends

app= FastAPI()

database_url = "sqlite:///./new.db"
engine = create_engine(database_url,connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class Todo(Base):
    __tablename__ = "todos"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String)
    completed = Column(Integer, nullable=False, default=0)

    Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def home(db: session = Depends(get_db)):

    return {"message": "Welcome to the FastAPI application with SQLAlchemy!"}