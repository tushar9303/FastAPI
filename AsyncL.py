import time
import asyncio
from fastapi import FastAPI

app = FastAPI() 
@app.get("/")
async def home():
    await asyncio.sleep(3)
    return {"message": "Welcome to the FastAPI application with async!"}
def task():
    print(f"Task {task} started")
    time.sleep(3)
    print(f"Task {task} completed")
    return f"Task {task} result"

async def async_task():
    print(f"Async task {async_task} started")
    await asyncio.sleep(3)
    print(f"Async task {async_task} completed")
    return f"Async task {async_task} result"