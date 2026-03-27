import json
from kafka import KafkaConsumer
from src.processor import OrderProcessor


class OrderConsumer:
    def __init__(self, bootstrap_servers: str = "localhost:9092", topic: str = "orders"):
        self.topic = topic
        self.processor = OrderProcessor()
        self.consumer = KafkaConsumer(
            topic,
            bootstrap_servers=bootstrap_servers,
            auto_offset_reset="earliest",
            value_deserializer=lambda m: json.loads(m.decode("utf-8")),
            consumer_timeout_ms=5000,
        )

    def consume(self, max_messages: int = 10) -> list:
        results = []
        count = 0
        for message in self.consumer:
            order = message.value
            result = self.processor.process(order)
            results.append(result)
            count += 1
            if count >= max_messages:
                break
        return results

    def close(self):
        self.consumer.close()