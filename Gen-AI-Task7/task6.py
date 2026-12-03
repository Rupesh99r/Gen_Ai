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


# Testing functions
p1 = Product("Laptop", 55000, "Electronics")
p2 = Product("Wireless Mouse", 1200, "Accessories")

print(p1)
print(p2)
print("Combined price:", p1 + p2)