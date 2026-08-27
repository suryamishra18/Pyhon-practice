accounts=[
    {"name":"fruit_cuts.ai","follower":508},
    {"name":"sanwairya_ai","follower":204},
    {"name":"ai_world_expressing","follower":200}
]
def show_accounts():
    for i in accounts:
        print(f"{i['name']}:{i['follower']} followers")
def add_accounts():
    name=input("Enter account name:")
    follower=int(input("Enetr your account follower:"))
    accounts.append({"name":name,"follower":follower})
add_accounts()
show_accounts()
    

    
    
