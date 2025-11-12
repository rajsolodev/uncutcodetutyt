from fastapi import FastAPI, Query
app = FastAPI()

conversion_rates = {
    "USD": 10,
    "EUR": 20,
    "INR": 30
}
@app.get("/convert")
def convert(
  amount: float = Query(...),
  from_currency: str = Query(...),
  to_currency: str = Query(...)
):
  if from_currency not in conversion_rates or to_currency not in conversion_rates:
    return {"error": "Invalid Currency Code"}
  in_inr = amount * conversion_rates[from_currency]
  converted = in_inr / conversion_rates[to_currency]
  return {
    "from": from_currency,
    "to": to_currency,
    "amount": amount,
    "converted": round(converted, 2)
  }