import json
with open("account.txt", "w") as file:
    file.write("\nEtah baby")
    file.write("\nFruits_cuts.ai")
    file.write("\nSanwariya")
with open("account.txt","r") as file:
    for line in file:
        print(line, end="")

accounts=[
    {"name":"fruit_cuts.ai","follower":508},
    {"name":"sanwairya_ai","follower":204},
    {"name":"ai_world_expressing","follower":200}
]
def load_accounts():
    global accounts
    try:
        with open("accounts.json","r") as file:
            accounts=json.load(file)
    except FileNotFoundError:
        pass
load_accounts()
def save_accounts():
    with open("accounts.json","w") as file:
        json.dump(accounts, file)
def show_accounts():
    for i in accounts:
        print(f"{i['name']}:{i['follower']} followers")
def add_accounts():
    name=input("Enter account name:")
    follower=int(input("Enetr your account follower:"))
    accounts.append({"name":name,"follower":follower})
    save_accounts()      
add_accounts()
show_accounts()

