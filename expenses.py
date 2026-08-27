  exp=[{
    "item":"Maggie","amount":10,"category":"food"}]
def show_exp():
    for x in exp:
        print(f" Your expenses item is {x["item"]} and total amount is {x["amount"]} and category is {x["category"]}.")

def add_exp():
    i=input("Enter your item:")
    a=float(input("Enter you amaount:"))
    c=input("Enter you category:")
    exp.append({"item":i,"amount":a,"category":c})
add_exp()
show_exp()

def total_exp():
    total=0
    for x in exp:
        total=total + x["amount"]
    return total
print("Total Expenses:",total_exp())

