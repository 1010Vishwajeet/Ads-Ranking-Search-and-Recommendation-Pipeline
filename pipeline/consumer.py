
import json
from kafka import KafkaConsumer
import redis

consumer = KafkaConsumer(
    'ad_events',
    bootstrap_servers='localhost:9092',
    value_deserializer=lambda m: json.loads(m.decode('utf-8'))
)

redis_client = redis.Redis(host='localhost', port=6379, db=0)

print("Consumer started... Listening to Kafka topic 'ad_events'.")
for message in consumer:
    event = message.value
    user_id = event['user_id']
    ad_id = event['ad_id']
    redis_client.hincrby(f"user:{user_id}:ad_clicks", ad_id, 1)
    print(f"Processed event: {event}")
