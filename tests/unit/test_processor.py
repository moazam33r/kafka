import pytest
from src.processor import OrderProcessor


class TestOrderProcessor:

    def setup_method(self):
        self.processor = OrderProcessor()

    def test_valid_order_sets_pending_status(self):
        order = {"id": "ORD-001", "product": "laptop", "qty": 1}
        result = self.processor.process(order)
        assert result["status"] == "pending"

    def test_missing_id_raises_value_error(self):
        with pytest.raises(ValueError, match="id saknas"):
            self.processor.process({"product": "laptop", "qty": 1})

    def test_missing_product_raises_value_error(self):
        with pytest.raises(ValueError, match="product saknas"):
            self.processor.process({"id": "ORD-002", "qty": 1})

    def test_invalid_qty_raises_value_error(self):
        with pytest.raises(ValueError, match="qty måste vara större än 0"):
            self.processor.process({"id": "ORD-003", "product": "mus", "qty": 0})

    def test_order_stored_after_process(self):
        order = {"id": "ORD-004", "product": "tangentbord", "qty": 2}
        self.processor.process(order)
        stored = self.processor.get("ORD-004")
        assert stored["product"] == "tangentbord"

    def test_confirm_order_changes_status(self):
        self.processor.process({"id": "ORD-005", "product": "mus", "qty": 1})
        result = self.processor.confirm("ORD-005")
        assert result["status"] == "confirmed"

    def test_confirm_nonexistent_order_raises_key_error(self):
        with pytest.raises(KeyError):
            self.processor.confirm("FINNS-EJ")

    def test_ship_confirmed_order(self):
        self.processor.process({"id": "ORD-006", "product": "skärm", "qty": 1})
        self.processor.confirm("ORD-006")
        result = self.processor.ship("ORD-006")
        assert result["status"] == "shipped"

    def test_ship_pending_order_raises_value_error(self):
        self.processor.process({"id": "ORD-007", "product": "skärm", "qty": 1})
        with pytest.raises(ValueError, match="confirmed"):
            self.processor.ship("ORD-007")

    def test_multiple_orders_stored_independently(self):
        self.processor.process({"id": "ORD-008", "product": "a", "qty": 1})
        self.processor.process({"id": "ORD-009", "product": "b", "qty": 2})
        assert self.processor.get("ORD-008")["product"] == "a"
        assert self.processor.get("ORD-009")["product"] == "b"