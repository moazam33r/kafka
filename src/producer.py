import json
from kafka import KafkaProducer


class OrderProducer:
    def __init__(self, bootstrap_servers: str = "localhost:9092", topic: str = "orders"):
        self.topic = topic
        self.producer = KafkaProducer(
            bootstrap_servers=bootstrap_servers,
            value_serializer=lambda v: json.dumps(v).encode("utf-8"),
        )

    def send(self, order: dict):
        if "id" not in order:
            raise ValueError("id saknas i order")
        future = self.producer.send(self.topic, value=order)
        self.producer.flush()
        return future

    def close(self):
        self.producer.close()