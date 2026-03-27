import pytest
from unittest.mock import MagicMock, patch
from src.producer import OrderProducer


class TestOrderProducer:

    @patch("src.producer.KafkaProducer")
    def test_send_calls_correct_topic(self, mock_kafka):
        mock_instance = MagicMock()
        mock_kafka.return_value = mock_instance

        producer = OrderProducer(topic="orders")
        order = {"id": "ORD-010", "product": "laptop", "qty": 1}
        producer.send(order)

        mock_instance.send.assert_called_once_with("orders", value=order)

    @patch("src.producer.KafkaProducer")
    def test_send_calls_flush(self, mock_kafka):
        mock_instance = MagicMock()
        mock_kafka.return_value = mock_instance

        producer = OrderProducer()
        producer.send({"id": "ORD-011", "product": "mus", "qty": 1})

        mock_instance.flush.assert_called_once()

    @patch("src.producer.KafkaProducer")
    def test_send_missing_id_raises_value_error(self, mock_kafka):
        mock_kafka.return_value = MagicMock()
        producer = OrderProducer()
        with pytest.raises(ValueError, match="id saknas"):
            producer.send({"product": "laptop", "qty": 1})

    @patch("src.producer.KafkaProducer")
    def test_close_calls_producer_close(self, mock_kafka):
        mock_instance = MagicMock()
        mock_kafka.return_value = mock_instance

        producer = OrderProducer()
        producer.close()

        mock_instance.close.assert_called_once()