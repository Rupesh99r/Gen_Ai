#reading all sales data from sales_text file and perform the statical operations
with open("Sales_data.txt",'r') as file:
    lines=file.readlines()
    sales=[int(line.strip()) for line in lines]
    Total_sales=sum(sales)
    print("Total sales :",Total_sales)
    Highest_sales=max(sales)
    print("Highest sales :",Highest_sales)
    lowest_sales=min(sales)
    print("Lowest sales :",lowest_sales)
    if sales:
        Average_sales=sum(sales)/len(sales)
        print(f"Average sales :{Average_sales:.2f}")