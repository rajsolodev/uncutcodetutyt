from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr

app = FastAPI()
users = []

class User(BaseModel):
  name: str
  email: EmailStr
  password: str

@app.post("/register")
def register(user: User):
  if any(u.email == user.email for u in users):
    raise HTTPException(status_code=400, detail="Email already exists")
  users.append(user)
  return {"message": "User registered successfully", "user": user}

@app.get("/register")
def all_user():
  return {"users": users}