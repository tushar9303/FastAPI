from fastapi import FastAPI

from pydantictus import BaseModel

app = FastAPI()

class User(BaseModel):
    name: str
    email: str

@app.post("/Create-users")
def Create_users(user: User):
    return {
        "message": "User created successfully","data": user
    }   