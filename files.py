from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.staticfiles import StaticFiles
import os
import shutil

app = FastAPI()

#step 1: Ensire upload folder exists
UPLOAD_DIR = "uploads"

if n