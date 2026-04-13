
from kafka import KafkaConsumer, KafkaProducer
import json
from app.agents.workflow import run_workflow
from app.core.redis_client import is_processed, mark_processed
import time

consumer = KafkaConsumer(
    'input-topic',
    bootstrap_servers='kafka:9092',
    value_deserializer=lambda m: json.loads(m.decode('utf-8')),
    group_id='group1'
)

producer = KafkaProducer(
    bootstrap_servers='kafka:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

for msg in consumer:
    key = f"msg:{msg.value.get('id')}"

    if is_processed(key):
        continue

    retry = 0
    while retry < 3:
        try:
            run_workflow(msg.value)
            mark_processed(key)
            break
        except Exception:
            retry += 1
            time.sleep(2 ** retry)

    if retry == 3:
        producer.send("dlq-topic", msg.value)
