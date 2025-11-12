from fastapi import FastAPI, Query
import random

app = FastAPI()
secret = random.randint(1, 50)

@app.get("/guess")
def guess(num: int = Query(...)):
  if num == secret:
    return {"message": "🎉 Correct Guess!"}
  elif num < secret:
    return {"message": "Too low! Try again."}
  else:
    return {"message": "Too high! Try again."}