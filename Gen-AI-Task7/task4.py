class Product:
    def __init__(self, name,price,category):
        self.name = name
        self.price = price
    def get_info(self):
        print(f"Product : {self.name} | Price : {self.price} | Category : {self.category}")
#Creating the child class
class Laptop(Product):
    def __init__(self, name, price, category, ram, processor):
        super().__init__(name, price, category)
        self.ram = ram
        self.processor = processor
    def get_info(self):
        print(f"[Laptop] {self.name} ({self.processor}, {self.ram} RAM) - ₹{self.price}")
#Creating the child class
class Mobile(Product):
    def __init__(self, name, price, category, storage, network):
        super().__init__(name, price, category)
        self.storage = storage
        self.network = network

    def get_info(self):
        print(f"[Mobile] {self.name} | {self.storage} | {self.network} | Price: ₹{self.price}")
# Testing polymorphism with a loop
devices = [
    Laptop("HP Pavilion", 65000, "Electronics", "16GB", "Intel Core i5"),
    Mobile("Galaxy S24", 76999, "Electronics", "256GB", "5G"),
    Laptop("ThinkPad E14", 68500, "Electronics", "16GB", "AMD Ryzen 5"),
    Mobile("Pixel 8a", 59999, "Electronics", "128GB", "5G"),
]

for device in devices:
    device.get_info()