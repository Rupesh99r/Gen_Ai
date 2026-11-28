#Creating the sales list from the task document
sales=[1200,450, 980, 1500, 3000]
#opening in the file in write mode and add sales data into the file
with open ("sales_data.txt",'w') as file:
    for sale in sales:
        file.write(str(sale) + '\n')
    print("Data successfully added into sales_data file")
# Checking the data in the file or not
with open("sales_data.txt",'r') as file:
    print("Content in the sales_data file:")
    print(file.read().strip())
# Adding the sales data in the csv format
with open("sales_data_csv.txt","w") as file:
    file.write(",".join(str(sale) for sale in sales) )
    print("Data successfully added into sales_data_csv file")
# Checking the data in the file or not
with open("sales_data_csv.txt",'r') as file:
    print("Content in the sales_data file:")
    print(file.read())