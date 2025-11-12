from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()
notes = []

class Note(BaseModel):
  title: str
  content: str

@app.post("/notes")
def create(note: Note):
  notes.append(note)
  return {"message": "Note added", "note": note}

@app.get("/notes")
def get_notes():
  return notes