class Product:
    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

    def __str__(self):
        return f"Product({self.name}, {self.price}, {self.category})"

    def __add__(self, other):
        if isinstance(other, Product):
            return self.price + other.price
        raise TypeError("Unsupported operand type(s) for +: 'Product' and '{}'".format(type(other).__name__))


class Inventory:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def remove_product(self, name):
        self.products = [p for p in self.products if p.name != name]

    def get_total_value(self):
        return sum(p.price for p in self.products)

    def show_all_products(self):
        for product in self.products:
            print(product)


class Store:
    def __init__(self, store_name):
        self.store_name = store_name
        self.inventory = Inventory()

    def add_new_product(self):
        name = input("Enter product name: ")
        price = float(input("Enter product price: "))
        category = input("Enter product category: ")
        product = Product(name, price, category)
        self.inventory.add_product(product)

    def show_summary(self):
        total_items = len(self.inventory.products)
        total_value = self.inventory.get_total_value()
        print(f"\n--- {self.store_name} Summary ---")
        print(f"Total items: {total_items}")
        print(f"Total value: {total_value}")


# Test the system:
# 1. Creating a Store object
store = Store("City Market")

# 2. Adding 3 products
store.add_new_product()
store.add_new_product()
store.add_new_product()

# 3. Showing summary (and all products)
store.inventory.show_all_products()
store.show_summary()

# 4. Using __add__ to combine prices of two products
if len(store.inventory.products) >= 2:
    combined = store.inventory.products[0] + store.inventory.products[1]
    print(f"\nCombined price of '{store.inventory.products[0].name}' and '{store.inventory.products[1].name}': {combined}")