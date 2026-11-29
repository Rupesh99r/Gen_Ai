import Math_utils as math
from Math_utils import square
import string_utils as s
import shop_package.discount as disc
from shop_package.billing import calculate_total
import shop_package.billing as bill
# Testing all functions
squr_5=square(5)
print("Square of 5 is", squr_5)
res1=math.add(10, 5)
print("Addition of 10 and 5 is", res1)
res2=math.subtract(10, 5)
print("Subtraction of 10 and 5 is", res2)
res3=math.square(10)
print("Square of 10 is", res3)
print("Capitalized string is", s.capitalize_words("hello world"))
print("Reversed string is", s.reverse_string("hello world"))
print("Word count is", s.word_count("hello world"))
print("Discounted price is", disc.apply_discount(1000, 10))
print("Total price is", calculate_total([100, 200, 300]))
print("Price with tax is", bill.apply_tax(1000))
print("Flat discounted price is", disc.flat_discount(100))