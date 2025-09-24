from kafka import KafkaProducer
import json

producer = KafkaProducer(
    bootstrap_servers="51.38.185.58",
    value_serializer=lambda v: json.dumps(v).encode("utf-8"),
)

message = {"data": [[1, 2], [3, 4]]}
producer.send(
    "alexis_topic",
    message,
).get(timeout=100)
