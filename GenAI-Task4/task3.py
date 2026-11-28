new_sales=[5000,2500,1700]
#Append the new sales into the sales_data file
with open("sales_data.txt",'a') as file:
    for sale in new_sales:
        file.write(str(sale) + '\n')
    print("Data successfully added into sales_data file")
# Checking the data in the file or not
with open("sales_data.txt",'r') as file:
    print("Content in the sales_data file:")
    print(file.read().strip())
#Counting number of lines 
with open("Sales_data.txt",'r') as file:
    lines=file.readlines()
    print("Number of lines in the file is:", len(lines))