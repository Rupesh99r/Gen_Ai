class Product:
    def __init__(self, name,price,category):
        self.name = name
        self.price = price
        self.category = category
    def get_info(self):
        print(f"Product : {self.name} | Price : {self.price} | Category : {self.category}")
# Creating a new child class
class ElectronicProduct(Product):
    def __init__(self,name,price,category,warranty_years):
        super().__init__(name,price,category)
        self.warranty_years = warranty_years
    def get_info(self):
        print (f"Product : {self.name} | Price : {self.price} | Category : {self.category} | WarrantyYear : {self.warranty_years}")
#Testing the inheritance
item=ElectronicProduct("Laptop",55000,"Electronics","1 year")
item.get_info()
        