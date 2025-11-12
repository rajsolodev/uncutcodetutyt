from fastapi import FastAPI, HTTPException

app = FastAPI()

todos = []

@app.post("/todos")
def create(todo: str):
  todos.append(todo)
  return {"message": "Todo added", "todos": todos}

@app.get("/todos")
def list_todos():
  return {"todos": todos}

@app.delete("/todos/{i}")
def delete(i: int):
  try:
    removed = todos.pop(i)
    return {"message": f"Removed '{removed}' "}
  except IndexError:
    raise HTTPException(status_code=404, detail="Todo not found")