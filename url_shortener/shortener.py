import redis
import time 
import os 
import random

r = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    port=int(os.getenv("REDIS_PORT", 6379)),
    password="mypassword",
    decode_responses=True
)
alphabets = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
def generate_key():
    num = random.randint(0,99)
    alph = random.choice(alphabets)
    return f"{alph}{num}"
def shorten_url(url: str):
    short_url = r.get(f"url:{url}")
    if short_url:
        print(f"short url: {short_url}")
        return short_url
    else:
        short_url = generate_key()
        r.set(f"url:{url}", short_url)
        r.set(f"short:{short_url}", url)
        print(f"short url: {short_url}")
        return short_url
