#Creating product class
class Product:
    def __init__(self, name,price,category):
        self.name = name
        self.price = price
        self.category = category
    def get_info(self):
        print(f"Product : {self.name} | Price : {self.price} | Category : {self.category}")
    def apply_discount(self,discount):
        amount = self.price*(discount/100)
        return self.price - amount
#Creating product class object
item1=Product("Laptop",55000,"Electronics")
item2=Product("Mobile",60000,"Electronics")
#Displaying them
item1.get_info()
item2.get_info()
#Applying discount
amount=item1.apply_discount(10)
print(f"Final amount : {amount} of {item1.name}")
        