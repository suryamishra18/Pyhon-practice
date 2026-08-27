orders = [
    {"client": "John", "amount": 100},
    {"client": "Sara", "amount": 30},
    {"client": "Raj", "amount": 75}
]
"""
high_value_clients = [yo["client"] for yo in orders if yo["amount"] >= 50]
print(high_value_clients)

sorted_orders=sorted(orders, key=lambda o: o["amount"])
print(sorted_orders)

def add_number(*args):
    total=0
    for num in args:
        total=total+num
    return total
count=int(input("how many numbers you want to be add:"))
numbers=[]
for i in range(count):
    n=int(input("Enter numbers:"))
    numbers.append(n)
results = add_number(*numbers)
print("Total:",results)"""

def show_sex(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

show_sex(name="surya", city="etah")

