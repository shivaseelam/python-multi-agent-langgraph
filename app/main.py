
from fastapi import FastAPI
from app.kafka.producer import send_event

app = FastAPI()

@app.post("/process")
def process(data: dict):
    send_event("input-topic", data)
    return {"status": "sent"}
