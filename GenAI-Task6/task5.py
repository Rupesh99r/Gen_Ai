cart=[]
total_bill=0
while True:
    price=input("Enter price")
    if price and price[0].lower()=='q':
        break
    try:
        temp=float(price)
        #Raising custom exception
        if temp<0:
            raise ValueError("Number entered is negative")
        cart.append(temp)
        print(f"Added {temp:.2f} to cart.")
        total_bill+=temp
    #Handling Error
    except ValueError as e:
        print(f"{e}")
print("Total items:", len(cart))
print(f"Total bill: {total_bill:.2f}")