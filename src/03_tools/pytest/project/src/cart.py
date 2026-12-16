class ShoppingCart:
    def __init__(self):
        self.items: list[dict] = []

    def add_item(self, name: str, price: float, qty: int = 1) -> None:
        if price <= 0:
            raise ValueError("Price must be positive")
        if qty < 1:
            raise ValueError("Quantity must be at least 1")
        self.items.append({"name": name, "price": price, "qty": qty})

    def subtotal(self) -> float:
        return sum(item["price"] * item["qty"] for item in self.items)

    def total_with_gst(self, gst_rate: float = 0.18) -> float:
        return self.subtotal() * (1 + gst_rate)

    def apply_coupon(self, code: str) -> float:
        total = self.subtotal()
        if code == "SAVE10":
            return total * 0.90
        if code == "FLAT50":
            if total < 200:
                raise ValueError("Minimum order of 200 required")
            return total - 50
        if code == "FREE":
            return 0.0
        raise ValueError("Invalid coupon code")

    def split_bill(self, people: int) -> float:
        # Intentional bug: doesn't validate people <= 0 (raises ZeroDivisionError instead of ValueError)
        return self.subtotal() / people

    def refund_to_upi(self, upi_id: str) -> bool:
        raise NotImplementedError("UPI refund not built yet")
