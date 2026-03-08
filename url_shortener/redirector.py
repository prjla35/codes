from fastapi import FastAPI
from fastapi.responses import RedirectResponse
import redis
import os
import time
from shortener import shorten_url

time.sleep(5)
app = FastAPI()
r = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    port=int(os.getenv("REDIS_PORT", 6379)),
    password="mypassword",
    decode_responses=True
)

@app.get("/shorten")
def shorten(url: str):
    short_url = shorten_url(url)
    return {"short_url": short_url}

@app.get("/{key}")
def redirect(key: str):
    url = r.get(f"short:{key}")
    if url:
        if not url.startswith(("http://", "https://")):
            url = "https://" + url
        return RedirectResponse(url)
    return {"error": "Short URL not found"}