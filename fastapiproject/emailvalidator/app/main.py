from fastapi import FastAPI
import re

app = FastAPI()

@app.get("/validate/{email}")
def validate_email(email: str):
  pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
  valid = bool(re.match(pattern, email))
  return {"email": email, "is_valid": valid}