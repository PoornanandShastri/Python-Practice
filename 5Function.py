# Exercise 5 — Function with Default and Keyword Arguments
# calculate_discount(price, discount=10, tax=0)
# Requirements:
# - Apply discount percentage.
# - Add tax percentage to the discounted price.
# - Return final price.
# - Demonstrate positional arguments, keyword arguments, and default arguments.

def calculate_discount(price,discount=10, tax=0):
    net_price = price - price*discount/100
    final_price= net_price + net_price*tax/100

    return  final_price

total1=calculate_discount(1000)
print(total1)
total2=calculate_discount(1000,tax=5)
print(total2)
total3= calculate_discount(1000,20,5)
print(total3)