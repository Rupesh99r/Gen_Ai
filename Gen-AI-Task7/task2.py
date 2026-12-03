#Creating the product class
class Product:
    def __init__(self, name,price,category):
        self.name = name
        self.__price = 0
        self.category = category
        self.set_price(price)
    #Creating setters for price
    def set_price(self,new_price):
        if new_price>0:
            self.__price = new_price
        else:
            print("Invalid price")
    #Creating getters for price
    def get_price(self):
        return self.__price
    def get_info(self):
            print(f"Product : {self.name} | Price : {self.__price} | Category : {self.category}")
#Testing the Encapsulation      
item=Product("Laptop",55000,"Electronics")
item.get_info()
print(f"Price of {item.name} is {item.get_price()}")
item.set_price(60000)
print(f"Price of {item.name} After updating is {item.get_price()}")
item.set_price(-90000)
print(f"Price of {item.name} After updating is {item.get_price()}")

        