# Lesson 1: Operator and Expressions
price = 1250
quantity = 0
subtotal = 0.0
discount = 0.10
total = 0.0

if quantity <= 0:
    raise ValueError("Quantity must be greater than zero.")
    
if discount < 0 or discount > 1:
    raise ValueError("Discount must be between 0 and 1.")

subtotal = price * quantity
total = subtotal * (1 - discount)

print(f"Total: {total}")