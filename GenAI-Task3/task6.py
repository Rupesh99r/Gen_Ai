#Creating the function price process
def process_prices(prices):
    disc_price=list(map(lambda amount:(amount-(amount*0.1)), prices))
    filtered_price=list(filter(lambda amount:amount>300, disc_price))
    return disc_price,filtered_price
discounted, filtered = process_prices([100, 500, 900, 50, 750])
print("Discounted prices (10% off):", discounted)
print("Filtered discounted prices (> 300):", filtered)