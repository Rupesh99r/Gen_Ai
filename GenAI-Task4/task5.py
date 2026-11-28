#Taking input from user of products 
products=[]
for i in range(3):
    ProductName=input(f"Enter the product name {i+1}:")
    ProductPrice=float(input(f"Enter the product price of {ProductName}:"))
    products.append((ProductName,ProductPrice))
#Writing data into the product files
with open("products.txt",'w') as file:
    for name,price in products:
        file.write(f"{name} | {price}\n")
# Reading data from the file and displaying them
with open("products.txt",'r') as file:
    for line in file:
        cleaned_line = line.strip()
        if cleaned_line:
            name, price = [part.strip() for part in cleaned_line.split("|", 1)]
            print(f"{name:<15}  {price}")