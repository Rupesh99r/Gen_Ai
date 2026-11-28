#Creating the dictionary using the details provided in the task
prices={"Mouse":500,"Keyboard":800,"Monitor":7000,"Pendrive":400,"Camera":5000}
# Writing the data in the file
with open ("discount_report.txt","w") as file:
    file.write(f"Product{'':<20} | Original Price | Discounted Price\n")
    for product, price in prices.items():
        x=float(input(f"Enter the discount percentage for {product}: "))
        discounted_price=price-(price*x/100)
        file.write(f"{product}{'':<20} | {price}{'':<12} | {discounted_price}\n")
# Reading the data from the file and displaying them
with open ("discount_report.txt","r") as file:
    print("Content in the file:")
    prices_list=file.read().strip()
    if prices_list:
        temp_list=prices_list.split("\n")
        temp= [t.split('|') for t in temp_list]
        print(len(temp))
        for i in temp:
            print(f"{i[0].strip():<20} | {i[1].strip():<14} | {i[2].strip()}")
        print("Total items:", len(temp)-1)
        print("Average discounted price:", sum(float(t[2].strip()) for t in temp[1:])/len(temp[1:]))
    
