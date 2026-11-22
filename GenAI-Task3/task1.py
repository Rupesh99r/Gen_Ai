#Creating a function of applying discount
def apply_discount(price, discount_percent=5):
    total_amount = price
    if discount_percent>60:
        print("Discount limit exceeded ")
    else:
        total_amount -=(price*(discount_percent/100))
    return total_amount
total_amount = apply_discount(1000,10)
print("Total amount after discount:", total_amount)
total_amount = apply_discount(500)
print("Total amount after discount:", total_amount)
total_amount = apply_discount(1000,61)
print("Total amount after discount:", total_amount)