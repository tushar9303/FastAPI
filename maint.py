from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return{
        "message": "Help Tushar"
    }
@app.get("/add")
def add_numbers(a: int, b: int):
    return {"result": a + b}