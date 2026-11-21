#Creating dictionary of price_dict
price_dict={"Laptop":50000
            , " Mouse":899
            , "Coffee Cup":99.99, 
            "Notebook":59
            , "Headphones":20000
            , "Bulb":200}
#Printing the dictionary
print("List of products",price_dict)
#adding new product into price_dict
price_dict["Key board"]=1999
#updating the price of Mouse
price_dict[" Mouse"]=1299
print("price_dict after adding new item and updating price of Mouse",price_dict)

#Removing bulb from the price dict
item_to_remove="Bulb"
if item_to_remove in price_dict:
    del price_dict[item_to_remove]
    print(f"{item_to_remove} has removed")
else:
    print(f"{item_to_remove} not found")

#finding average    
Total_price=0
for key in price_dict.keys():
    Total_price+=int(price_dict[key])
average_price=Total_price/len(price_dict)

print("The average price is",round(average_price,2))

    