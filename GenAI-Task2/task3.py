#creating a order list
orders = []
#create while to take input from user for the choice 
while True:
    print("\n--- Order Menu ---")
    print("1 — Add order amount")
    print("2 — Show all orders and totals after applying discounts")
    print("q — Quit")
    
    choice = input("Choose an option: ").strip().lower()
    
    if choice == 'q':
        print("Exiting program.")
        break
        
    elif choice == '1':
        amount = float(input("Enter order amount: "))
        orders.append(amount)
        print(f"Added order: {amount}")
        
    elif choice == '2':
        if not orders:
            print("No orders recorded yet.")
        else:
            #apply discounts on the all orders
            print("\nOrder Summary:")
            total_after_discount = 0
            idx=1
            for  order in orders:
                if order >= 2000:
                    final_amount =order-( order * 0.15)  
                elif order >= 1500:
                    final_amount =order-( order * 0.1) 
                elif order >= 1000:
                    final_amount =order-( order * 0.07)   
                else:
                    final_amount= order
                
                total_after_discount += final_amount
                print(f"Order {idx}: Original = {order:.2f}, Final = {final_amount:.2f}")
                idx += 1
                
            print(f"Total after discounts: {total_after_discount:.2f}")
            
    else:
        print("Invalid input! Please select 1, 2, or q.")
        continue