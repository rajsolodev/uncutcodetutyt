from fastapi import FastAPI
import time
import asyncio
import requests
import httpx

app = FastAPI()

@app.get("/sync")
def sync_fetch():
  print("\n Running SYNC requests (blocking)...")
  start = time.time() * 1000
  urls = [f"https://jsonplaceholder.typicode.com/posts/{i}" for i in range(1, 6)]
  results = []
  for url in urls:
    print(f"Starting request: {url}")
    res = requests.get(url)
    print(f"Completed request: {url}")
    results.append(res.json())
  end = time.time() * 1000
  total = round(end - start, 2)
  print(f"SYNC Total Time: {total} ms\n")
  return {
        "type": "sync",
        "total_time": total,
        "results_count": len(results)
    }

@app.get("/async")
async def async_fetch():
  print("\n Running ASYNC requests (non-blocking)...")
  start = time.time() * 1000
  urls = [f"https://jsonplaceholder.typicode.com/posts/{i}" for i in range(1, 6)]

  async def fetch(url, client):
    print(f"Starting request: {url}")
    res = await client.get(url)
    print(f"Completed request: {url}")
    return res.json()
  
  async with httpx.AsyncClient() as client:
    results = await asyncio.gather(*(fetch(url, client) for url in urls))

  end = time.time() * 1000
  total = round(end - start, 2)
  print(f"ASYNC Total Time: {total} ms\n")
  return {
        "type": "async",
        "total_time": total,
        "results_count": len(results)
    }



