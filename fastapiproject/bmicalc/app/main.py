from fastapi import FastAPI
from pydantic import BaseModel, Field
app = FastAPI()

class Person(BaseModel):
  height: float = Field(..., description="Height in centimeters (cm)")
  weight: float = Field(..., description="Weight in Kilograms (kg)")

@app.post("/bmi")
def bmi_calc(person: Person):
  bmi = person.weight / (person.height / 100)**2
  if bmi < 18.5:
    advice = "Eat more calories and exercise lightly."
  elif bmi < 24.9:
    advice = "Maintain your current diet and routine."
  elif bmi < 29.9:
    advice = "Reduce carbs and start regular exercise."
  else:
    advice = "Consult a nutritionist for a healthy plan."
  return {"bmi": round(bmi, 2), "advice":advice}