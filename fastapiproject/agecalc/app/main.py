from fastapi import FastAPI
from datetime import date, datetime
app = FastAPI()
@app.get("/age/{dob}")
def calc_age(dob: str):
  birth = datetime.strptime(dob, "%Y-%m-%d").date()
  today = date.today()
  age = today.year - birth.year - ((today.month, today.day) < (birth.month, birth.day))
  return {"dob": dob, "age": age}

