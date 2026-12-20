# Task: Create a function inventory_summary(products) that returns a dictionary containing:
# 1. total_inventory_value: Total value of all products.
# 2. most_expensive_product: Name of the product with the highest price.
# 3. low_stock_products: Product names where quantity is less than or equal to 4.
# 4. product_values: Dictionary mapping each product name to its inventory value (price × quantity).


products = [
    {"name": "Laptop", "price": 60000, "quantity": 3},
    {"name": "Mouse", "price": 500, "quantity": 10},
    {"name": "Keyboard", "price": 1500, "quantity": 5},
    {"name": "Monitor", "price": 12000, "quantity": 4}
]



def inventory_summary(products):
    most_expensive = max(products, key=lambda item: item["price"])
    dictonary ={
    "total_inventory_value" : sum([item["price"]* item["quantity"]for item in products]),
    #"most_expensive_product" : [item["name"] for item in products if item["price"]==max(items["price"] for items in products)],
    "most_expensive_product" : most_expensive["name"],
    "low_stock_products " : [item["name"] for item in products if item["quantity"] <=4 ],
    "product_values" : {item["name"] : item["price"] * item["quantity"] for item in products}
    }
    
    return dictonary

result=inventory_summary(products)
print(result)