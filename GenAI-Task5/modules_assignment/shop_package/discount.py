#Applying the discount to the price
apply_discount= lambda price, discount: price - (price * discount / 100) if discount > 0 and discount <= 100 else "Invalid discount percentage"
#Applying a flat discount of 50 
def flat_discount(price):
    if price >50:
        return price -50
    elif price <=50:
        return 0
    else:
        return "Invalid price"