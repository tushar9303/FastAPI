from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.staticfiles import StaticFiles
import os
import shutil

app = FastAPI()

#step 1: Ensire upload folder exists
UPLOAD_DIR = "uploads"

if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)

#step 2: static files setup
app.mount("/uploads", StaticFiles(directory=UPLOAD_DIR), name="uploads")

#step 3: upload file api
@app.post("/upload")
def upload_file(file: UploadFile = File(...)):
    filename = file.filename
    file_path = os.path.join(UPLOAD_DIR, filename)

    if not filename:
        raise HTTPException(status_code=400, detail="No file uploaded")

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return{
        "message": "File uploaded successfully",
        "Filename": filename,
        "file_Url": f"http://localhost:8000/uploads/{filename}"
    }

 #Step 4: get file api
@app.get("/files/{filename}") 
def get_file(filename: str):
    file_path = os.path.join(UPLOAD_DIR, filename)

    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found")

    return {
        "message": "File retrieved successfully",
        "Filename": filename,
        "file_Url": f"http://127.0.0.1:8000/uploads/{filename}"
    }

@app.get("/")
def read_root():
    return {"message": "Welcome to the File Upload API. Use /upload to upload files and /files/{filename} to retrieve them."}