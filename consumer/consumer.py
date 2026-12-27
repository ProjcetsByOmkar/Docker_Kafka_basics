import os
from kafka import KafkaConsumer

consumer = KafkaConsumer(
    os.getenv("KAFKA_TOPIC", "orders"),
    bootstrap_servers=os.getenv(
        "KAFKA_BOOTSTRAP_SERVERS",
        "localhost:9092"
    ),
    group_id=os.getenv(
        "KAFKA_GROUP_ID",
        "order-consumer-group"
    ),
    auto_offset_reset=os.getenv(
        "KAFKA_AUTO_OFFSET_RESET",
        "earliest"
    )
)

for message in consumer:
    print(message.value)