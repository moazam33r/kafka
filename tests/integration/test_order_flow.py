import pytest
import json
import time
from kafka import KafkaProducer, KafkaConsumer
from src.processor import OrderProcessor


BOOTSTRAP = "localhost:9092"
TOPIC = "orders-test"


@pytest.fixture(scope="module")
def kafka_producer():
    producer = KafkaProducer(
        bootstrap_servers=BOOTSTRAP,
        value_serializer=lambda v: json.dumps(v).encode("utf-8"),
    )
    yield producer
    producer.close()


@pytest.fixture(scope="module")
def kafka_consumer():
    consumer = KafkaConsumer(
        TOPIC,
        bootstrap_servers=BOOTSTRAP,
        auto_offset_reset="earliest",
        value_deserializer=lambda m: json.loads(m.decode("utf-8")),
        consumer_timeout_ms=5000,
    )
    yield consumer
    consumer.close()


def test_message_sent_and_received(kafka_producer, kafka_consumer):
    order = {"id": "INT-001", "product": "laptop", "qty": 1}
    kafka_producer.send(TOPIC, value=order)
    kafka_producer.flush()
    time.sleep(1)

    received = []
    for message in kafka_consumer:
        received.append(message.value)
        break

    assert any(m["id"] == "INT-001" for m in received)


def test_processor_handles_consumed_message():
    processor = OrderProcessor()
    order = {"id": "INT-002", "product": "mus", "qty": 2}
    result = processor.process(order)
    assert result["status"] == "pending"
    processor.confirm("INT-002")
    assert processor.get("INT-002")["status"] == "confirmed"