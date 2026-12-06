from fastapi import FastAPI

app = FastAPI()

#home Route
@app.get("/")
def home():
    return {"message": "Hello, World!"}

#about Route
@app.get("/about")
def about():
    return {"message": "This is the about page."}

#about Route
@app.get("/users/{user_id}")
def get_users(user_id: int):
    return {
        "User ID": user_id
    }