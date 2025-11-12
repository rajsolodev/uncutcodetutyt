from fastapi import FastAPI
import re

app = FastAPI()

@app.get("/password-strength/{password}")
def password_strength(password: str):
  length = len(password) >= 8
  has_digit = re.search(r"\d", password)
  has_upper = re.search(r"[A-Z]", password)
  has_special = re.search(r"[@$!%*?&]", password)

  score = sum(bool(x) for x in [length, has_digit, has_upper, has_special])

  status = {1: "Weak", 2: "Average", 3: "Good", 4: "Strong"}[score]
  return {"password": password, "status": status}