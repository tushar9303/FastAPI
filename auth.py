from fastapi import FastAPI, HTTPException, Depends, Header
from jose import jwt, JWTError
from fastapi.security import OAuth2PasswordBearer,OAuth2PasswordRequestForm 
from datetime import datetime, timedelta, timezone
from passlib.context import CryptContext


app = FastAPI()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

secret_key = "your_secret_key"
algorithm = "HS256"
ASCESS_TOKEN_EXPIRE_MINUTES = 30

Pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

fake_users_db = {
    "admin": {
        "username": "admin",
        "hashed_password": Pwd_context.hash("password"),
    }
}

def hash_password(password: str):
    return Pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str):
    return Pwd_context.verify(plain_password, hashed_password)

def Create_token(data: dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=30)
    to_encode.update({"exp": expire})
    token = jwt.encode(to_encode, secret_key, algorithm=algorithm)
    return token

@app.post("/login")
def login(username: str, password: str):
    if username == "admin" and password == "password":
        token = Create_token({"sub": username})
        return {"access_token": token}
    else:
        raise HTTPException(status_code=401, detail="Invalid credentials")

@app.post("/LoginOAuth")
def login_oauth(form_data: OAuth2PasswordRequestForm = Depends()):
    user = fake_users_db.get(form_data.username)
    if not user or not verify_password(form_data.password, user["hashed_password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = Create_token({"sub": form_data.username})
    return {"access_token": token}

def Verify_token_o(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, secret_key, algorithms=[algorithm])
        username = payload.get("sub")
        if username is None:
            raise HTTPException(status_code=401, detail="Invalid token")
        return username
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired")
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

def verify_token(token: str = Header(...)):
    try:
        payload = jwt.decode(token, secret_key, algorithms=[algorithm])
        username = payload.get("sub")
        if username is None:
            raise HTTPException(status_code=401, detail="Invalid token")
        return username
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired")
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

@app.get("/protected")
def protected_route(username: str = Depends(verify_token)):
    return {"message": f"Hello, {username}. You have access to this protected route."}

@app.get("/protected_oauth")
def protected_route_oauth(username: str = Depends(Verify_token_o)):
    return {"message": f"Hello, {username}. You have access to this protected route using OAuth2!"}