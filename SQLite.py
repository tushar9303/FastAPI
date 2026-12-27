import sqlite3
from fastapi import FastAPI, Request

app = FastAPI()

conn = sqlite3.connect("test.db", check_same_thread=False)

cursor =conn.cursor()

cursor.execute('''CREATE TABLE IF NOT EXISTS todos
              (id INTEGER PRIMARY KEY AUTOINCREMENT,
              title TEXT NOT NULL,
              description TEXT,
              completed BOOLEAN NOT NULL CHECK (completed IN (0, 1)))''')

conn.commit()

@app.get("/todos")
def get_todos():
    cursor.execute("SELECT * FROM todos")
    todos = cursor.fetchall()
    return {"todos": todos}

