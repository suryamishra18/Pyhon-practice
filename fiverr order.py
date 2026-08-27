import json
orders=[
    {"client": "John Doe",
     "amount": 100,
     "gig_type": "web development"}
]

def load_orders():
    global orders
    try:
        with open("order.json","r") as file:
            orders = json.load(file)
    except FileNotFoundError:
        pass
load_orders()
    
def show_orders():
    for o in orders:
        print(f"Client: {o['client']} Amount: {o['amount']} Gig Type: {o ['gig_type']}")

def save_orders():
    with open("order.json","w") as file:
        json.dump(orders, file)

def add_orders():
    client=input("Enter your name:")
    amount=float(input("Enter your order amount:"))
    gig=input("Enter your gig type;")
    orders.append({"client":client,"amount":amount,"gig_type":gig})
    save_orders()
add_orders()
show_orders()

def total_earnings():
    total=0
    for o in orders:
        total=total + o["amount"]
    return total
print("Total Earnings:", total_earnings())

def highest_order():
    high_amount=0
    high_client=""
    for high in orders:
        if high["amount"]>high_amount:
            high_amount=high["amount"]
            high_client=high["client"]
    return high_amount, high_client
amount,client=highest_order()    
print("Highest amount:", amount, "Client name:", client)

high_value_clients=[yo['clients'] for yo in orders if yo['amount']>=50]
print(high_value_clients)




