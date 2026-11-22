# creating lambda function for gst calculation
gst= lambda price:price+(0.18 * price)
print(gst(100))
#  creating lambda function for gst calculation +  discount
gst_disc= lambda price, discount: gst(price-(price*(discount/100))) if discount<100 else gst(price)
final_price=gst_disc(1000,10)
print("Final price after discount: " ,final_price)
final_price=gst_disc(1000,100)
print("Final price after discount: " ,final_price)