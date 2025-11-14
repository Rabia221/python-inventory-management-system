import json

class Inventory:
    def __init__(self, filename="inventory.json"):
        self.filename = filename
        try:
            with open(self.filename, "r") as f:
                self.products = json.load(f)
        except:
            self.products = {}

    def save_data(self):
        with open(self.filename, "w") as f:
            json.dump(self.products, f, indent=4)

    def add_product(self):
        name = input("Enter product name: ")
        quantity = int(input("Enter quantity: "))
        price = float(input("Enter price: "))
        self.products[name] = {"quantity": quantity, "price": price}
        self.save_data()
        print("Product added!")

    def update_stock(self):
        name = input("Enter product name: ")
        if name in self.products:
            qty = int(input("Enter new quantity: "))
            self.products[name]["quantity"] = qty
            self.save_data()
            print("Stock updated!")
        else:
            print("Product not found!")

    def view_inventory(self):
        print("\n--- Inventory ---")
        for p, d in self.products.items():
            print(f"{p}: {d['quantity']} in stock - Rs.{d['price']}")

inventory = Inventory()
while True:
    print("\n1. Add Product\n2. Update Stock\n3. View Inventory\n4. Exit")
    choice = input("Choose: ")
    if choice == '1':
        inventory.add_product()
    elif choice == '2':
        inventory.update_stock()
    elif choice == '3':
        inventory.view_inventory()
    elif choice == '4':
        break
