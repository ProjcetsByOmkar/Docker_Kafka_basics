import os
from kafka import KafkaProducer

BOOTSTRAP_SERVERS = os.getenv(
    "KAFKA_BOOTSTRAP_SERVERS",
    "localhost:9092"
)

TOPIC = os.getenv("KAFKA_TOPIC", "orders")

producer = KafkaProducer(
    bootstrap_servers=BOOTSTRAP_SERVERS
)

producer.send(TOPIC, b"Hello Kafka")

producer.flush()
producer.close()