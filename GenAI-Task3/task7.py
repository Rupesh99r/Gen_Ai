#creating a add_price function
def add_price(prices_list, price):
    if price<0:
        print("Please add a positive price")
    else:
        prices_list.append(price)
def get_average_price(prices_list):
    if len(prices_list)>0:
        return sum(prices_list)/len(prices_list)
    return 0
def get_max_price(prices_list):
    if len(prices_list)>0:
        return max(prices_list)
    return 0
prices_list =[]
#create while to take input from user for the choice 
while True:
    print("\n--- Order Menu ---")
    print("1 — Add price ")
    print("2 — Show average price ")
    print("3 — Show highest price ")
    print("q — Quit")
    
    choice = input("Choose an option: ").strip().lower()
    
    if choice == 'q':
        print("Exiting program.")
        break
        
    elif choice == '1':
        price = float(input("Enter price of product: "))
        add_price(prices_list,price)
        print(f"Added order price: {price}")
        
    elif choice == '2':
        if not prices_list:
            print("No prices are available in price list")
        else:
            average_price = get_average_price(prices_list)
            print(f"Average price: {average_price}")
    elif choice == '3':
        if not prices_list:
                    print("No prices are available in price list")
        else:
            highest_price = get_max_price(prices_list)
            print(f"Highest price: {highest_price}")
    else:
        print("Invalid input! Please select 1, 2, 3 or q.")
        continue
        
        