#Creating a list of products
products = ["Laptop", " Mouse", "Coffee Cup", "Notebook", "Headphones", "Bulb"]
# Printing the list of products
print("List of products:", products)
# Creating a sample product of tuple
sample_product =("Laptop", 50000, "Electronics")
#Printing the sample product
print("Sample product:", sample_product)
#Printing the last product
print("Last product in the list:", products[-1])
#Printing the second product
print("Second product in the list:", products[1])
#Adding two products at the end of the list
products.append("Television")
products.append("Tablet")
#Printing the updated list of products
print("Updated list of products:", products)
temp_product=list(sample_product)
temp_product[1]=45000
sample_product=tuple(temp_product)
#Printing the updated sample product    
print("Updated sample product:", sample_product)