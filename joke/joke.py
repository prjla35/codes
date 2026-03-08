from fastapi import FastAPI
from fastapi.responses import JSONResponse
import redis
import time 
import os 
import requests
from bs4 import BeautifulSoup
time.sleep(5)
app = FastAPI()
r = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    port=int(os.getenv("REDIS_PORT", 6379)),
    password="mypassword",
    decode_responses=True
)
@app.get("/joke")
def joke():
    if r.exists("joke_cache"):
        joke = r.get("joke_cache")
        return JSONResponse({"joke":joke, "source":"cache"})
    else:
        rawjoke = requests.get("https://icanhazdadjoke.com/")
        soup = BeautifulSoup(rawjoke.content, 'html.parser')
        joke = soup.find('p', class_='subtitle').text
        print(joke)
        r.setex("joke_cache", 10, joke)
        return JSONResponse({"joke":joke, "source":"api"})