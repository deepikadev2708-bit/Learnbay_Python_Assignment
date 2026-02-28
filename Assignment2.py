discount = 500

def display_product():
    id = 101
    prodName = "iPhone 14 Pro"
    price = 145000
    
    print(f"Id: {id}")
    print(f"Product Name: {prodName}")
    print(f"Price: {price}")
    
    total_price = price - discount
    print(f"Total price after discount: {total_price}")

display_product()

def calculate_total(quantity):
    price = 145000
    
    total = quantity * price
    final_price = total - discount
    
    return final_price

result = calculate_total(3)
print(f"Final total price: {result}")