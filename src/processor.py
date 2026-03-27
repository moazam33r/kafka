class OrderProcessor:
    def __init__(self):
        self.orders = {}

    def process(self, order: dict) -> dict:
        if "id" not in order:
            raise ValueError("id saknas")
        if "product" not in order:
            raise ValueError("product saknas")
        if "qty" not in order or order["qty"] <= 0:
            raise ValueError("qty måste vara större än 0")

        order["status"] = "pending"
        self.orders[order["id"]] = order
        return order

    def confirm(self, order_id: str) -> dict:
        if order_id not in self.orders:
            raise KeyError(f"Order {order_id} hittades inte")
        self.orders[order_id]["status"] = "confirmed"
        return self.orders[order_id]

    def ship(self, order_id: str) -> dict:
        if order_id not in self.orders:
            raise KeyError(f"Order {order_id} hittades inte")
        if self.orders[order_id]["status"] != "confirmed":
            raise ValueError("Order måste vara confirmed innan den kan shipas")
        self.orders[order_id]["status"] = "shipped"
        return self.orders[order_id]

    def get(self, order_id: str) -> dict:
        if order_id not in self.orders:
            raise KeyError(f"Order {order_id} hittades inte")
        return self.orders[order_id]