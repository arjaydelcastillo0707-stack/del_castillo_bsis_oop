class Product:
    def __init__(self, product_id: str, name: str, price: float, quantity: int):
        self.product_id = product_id.strip()
        self.name = name.strip()
        self.price = price
        self.quantity = quantity

    def to_record(self) -> str:
        return f"{self.product_id},{self.name},{self.price},{self.quantity}\n"

    def __str__(self) -> str:
        return f"ID: {self.product_id}, Name: {self.name}, Price: {self.price}, Quantity: {self.quantity}"
