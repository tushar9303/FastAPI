# import requests

# response = requests.get('https://jsonplaceholder.typicode.com/posts')
# data = response.json()

# print(data[:2])  # Print the first two posts

from fastapi import FastAPI,HTTPException
import requests

app = FastAPI()

#Get all data from the API
@app.get("/posts")
def get_posts():
    response = requests.get('https://jsonplaceholder.typicode.com/posts')
    data = response.json()
    return data

@app.get("/posts/{post_id}")
def get_post(post_id: int):
    response = requests.get(f'https://jsonplaceholder.typicode.com/posts/{post_id}')
    data = response.json()
    if not data:
        raise HTTPException(status_code=404, detail="Post not found") 
    return data