#Getting the all details from the previous 
products = ["Laptop", " Mouse", "Coffee Cup", "Notebook", "Headphones", "Bulb"]
categories=["Electronics", "Electronics", "Home Appliance", "Stationery", "Electronics", "Electronics", "Home Appliance", "Home Appliance"]
price_dict={"Laptop":50000
            , " Mouse":899
            , "Coffee Cup":99.99, 
            "Notebook":59
            , "Headphones":20000
            , "Bulb":200}
#Creating a catalog

catalog=[]
for i in range(len(products)):
    catalog.append((products[i],price_dict[products[i]],categories[i]))

#printing the catalog
print("Catalog\n",catalog)

#Creating the category_to_products list

category_to_products={}
for product_name,price,category in catalog:
    if category not in category_to_products:
        category_to_products[category]=[]
    category_to_products[category].append(product_name)
    
print("Category to products \n", category_to_products)

#Finding the max category and printing it.
max_count=0
max_category=""
for category, prod_list in category_to_products.items():
    if len(prod_list) > max_count:
        max_count = len(prod_list)
        max_category = category

print(f"The maximum number products is {max_count} under {max_category}")
print(f"The max category products are {category_to_products[max_category]}")