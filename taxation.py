import sys

if len(sys.argv) == 3:
    price = sys.argv[1]
    tax = sys.argv[2]
    print("User provided input values:")
else:
    print("Using default values:")
    price = "800"
    tax = "6"
price = float(price)
tax = float(tax)

amount = price + (price * (tax / 100))

print("Price of the product:", price)
print("Tax:", tax)
print("Total payable amount:", amount)