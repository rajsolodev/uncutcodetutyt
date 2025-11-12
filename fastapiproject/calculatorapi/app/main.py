from fastapi import FastAPI, Query
app = FastAPI()

@app.get("/calc")
def calculate(a: float = Query(...), b: float = Query(...), op: str = Query("add")):
  if op == "add":
    result = a + b
  elif op == "sub":
    result = a - b
  elif op == "multi":
    result = a * b
  elif op == "div":
    result = a / b
  else:
    result = "Invalid operation"
  return {"a": a, "b": b, "operation": op, "result": result}
