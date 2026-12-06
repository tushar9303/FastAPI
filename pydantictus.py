from fastapi import FastAPI
from pydantic import BaseModel

from Query_param import User

app = FastAPI()


class Address(BaseModel):
    street: str
    city: str
    state: str
    zip_code: str

class Users(BaseModel):
    name: str
    age : int
    email: str
    address: Address


@app.post("/create_user")
def create_user(user: Users):
        return {
            "message": "User created successfully",
            "data": user
        }