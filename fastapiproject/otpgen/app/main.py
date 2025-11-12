from fastapi import FastAPI
import random
app = FastAPI()
@app.get("/otp")
def generate_otp():
  otp = random.randint(100000, 999999)
  return {"OTP": otp}