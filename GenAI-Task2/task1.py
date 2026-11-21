#Taking input and handling the output
try:
    order_amount=float(input("Enter the order amount"))
    #applying discount on the order amount
    final_amount=0
    if order_amount<=0:
        print("Please enter a positive amount")
    else:
        if order_amount>=2000:
            final_amount=order_amount-(order_amount*0.15)
        elif order_amount>=1500:
            final_amount=order_amount-(order_amount*0.1)
        
        elif order_amount>=1000:
            final_amount=order_amount-(order_amount*0.07)
        
        else:
            final_amount=order_amount
        tax=final_amount*0.05
        total_amount=final_amount+tax
        print(f"subtotal: {final_amount}\ntax_amount: {tax}\nfinal total:{total_amount}")
      
  
except ValueError:
    print("Please enter numeric order amount")




    

