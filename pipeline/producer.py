
import json
import random
from datetime import datetime
from kafka import KafkaProducer

KAFKA_TOPIC = "ad_events"
KAFKA_BROKER = "localhost:9092"

producer = KafkaProducer(
    bootstrap_servers=KAFKA_BROKER,
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

def generate_event():
    return {
        "timestamp": datetime.utcnow().isoformat(),
        "user_id": random.randint(1, 1000),
        "ad_id": random.randint(1, 50),
        "query": random.choice(["shoes", "books", "electronics", "groceries", "fitness"]),
        "device": random.choice(["mobile", "desktop", "tablet"]),
        "location": random.choice(["NY", "CA", "TX", "FL", "IL"]),
        "click": random.choice([0, 1])
    }

if __name__ == "__main__":
    for _ in range(100):
        event = generate_event()
        producer.send(KAFKA_TOPIC, event)
        print(f"Produced: {event}")
