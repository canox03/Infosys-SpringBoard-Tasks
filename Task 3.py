class Inventory:
    def __init__(self, inventory):
        self.inventory = inventory

    # 1️⃣ Sell a product
    def sell(self, product, quantity):
        if product not in self.inventory:
            return f"{product} not found in inventory."

        if self.inventory[product]["stock"] < quantity:
            return f"Insufficient stock for {product}."

        self.inventory[product]["stock"] -= quantity
        return f"Sold {quantity} {product}(s)."

    # 2️⃣ Calculate total inventory value
    def total_value(self):
        return sum(
            item["price"] * item["stock"]
            for item in self.inventory.values()
        )

    # 3️⃣ Identify low-stock items
    def low_stock_items(self, threshold=10):
        return {
            product: details
            for product, details in self.inventory.items()
            if details["stock"] < threshold
        }


# ---------------- Example Usage ----------------

inventory_data = {
    "Laptop": {"price": 60000, "stock": 5},
    "Mouse": {"price": 500, "stock": 50},
    "Keyboard": {"price": 1500, "stock": 20}
}

store = Inventory(inventory_data)

print(store.sell("Laptop", 2))      # Sell product
print(store.sell("Laptop", 10))     # Prevent overselling

print("\nTotal Inventory Value:", store.total_value())

print("\nLow Stock Items:")
print(store.low_stock_items())
