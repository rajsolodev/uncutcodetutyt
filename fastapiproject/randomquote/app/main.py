from fastapi import FastAPI
import random
app = FastAPI()
quotes = [
    "Believe in yourself!",
    "Keep pushing forward.",
    "Dream big, work hard.",
    "Every day is a new chance."
]
@app.get("/quote")
def get_quote():
  return {"quote": random.choice(quotes)}