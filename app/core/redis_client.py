
import redis

r = redis.Redis(host='redis', port=6379, decode_responses=True)

def is_processed(key):
    return r.exists(key)

def mark_processed(key):
    r.set(key, "done")
