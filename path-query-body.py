from fastapi import FastAPI
from pydantic import BaseModel 



app = FastAPI()

users = []


class User(BaseModel):
    name: str
    age: int

@app.post("/Users")
def create_user(user: User):
    users.append(user)
    return {"message": "User added", "data": user}

@app.put("/Users/{user_id}")
def update_user(user_id: int, user: User,notify: bool = False):
    if user_id <  len(users):
        users[user_id] = user
        return {"message": "User updated", "data": user, "notify": notify}
    else:           
        return {"message": "User not found", "data": None}

