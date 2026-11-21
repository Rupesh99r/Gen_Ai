#taking the list for question
orders=[1200,2500,800,1750,3000]
#Calculating the discount and final amount after discount and storing in the dictionary and returning it
def discount_calulator(order_amount):
    amount_details=dict()
    if order_amount>=2000:
        final_amount=order_amount-(order_amount*0.15)
        amount_details={"order_amount": order_amount, "final_amount": final_amount,"discount_pct":15}
    elif order_amount>=1500:
        final_amount=order_amount-(order_amount*0.1)  
        amount_details={"order_amount": order_amount, "final_amount": final_amount,"discount_pct":10}      
    elif order_amount>=1000:
        final_amount=order_amount-(order_amount*0.07)
        amount_details={"order_amount": order_amount, "final_amount": final_amount,"discount_pct":7}
    else:
        final_amount=order_amount
        amount_details={"order_amount": order_amount, "final_amount": final_amount,"discount_pct":0}
    return amount_details
order_details=[]
total_revenue=0
total_discount=0

# iterate over order list to apply the discount and calculate the total revenue
for order in orders:
    order_details.append(discount_calulator(order))
    
#print the order details in table format
print(f"{'Order Amount':<15} | {'Discount':<10} | {'Final Amount':<15}")
print("-" * 46)
for od in order_details:
    print(f"{od["order_amount"]:<15} -> {f'{od["discount_pct"]}%':<10} -> {od["final_amount"]:<15.2f}")
    if od["discount_pct"]>0:
        total_discount +=1
    total_revenue +=od["final_amount"]
print("-" * 46)
print(f"Total Revenue after discounts: {total_revenue:.2f}")
print(f"Number of orders that received a discount: {total_discount}")