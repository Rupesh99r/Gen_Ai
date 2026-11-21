#Creating a categories from products of task 1
categories=["Electronics", "Electronics", "Home Appliance", "Stationery", "Electronics", "Electronics", "Home Appliance", "Home Appliance"]
#Creating categories of set
categories_set=set(categories)
#print the categories set
print("The set of categories of products",categories_set)
#adding new categories into the set
categories_set.add("Clothes")
#adding the duplicate categories into the set
categories_set.add("Electronics")
#Print the set to check whether the duplicate are present or not
print("Categories set after adding",categories_set)
# Checking Home Appliance is present in the set or not
isPresent="Home Appliance" in categories_set
print("Home Appliance is present in the set or not:" , isPresent)
# Printing how many unique categories 
print("unique categories of set is",len(categories_set))