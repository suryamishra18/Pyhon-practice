import os
folder="C:/users"
content=os.listdir(folder)
for c in content:
    print(c)
f_t_check="c:/users/username/testfolder"
if not os.path.exists(f_t_check):
    print("Folder does not exist")
    os.makedirs(f_t_check)
    print("Folder created")
else:
    print("Folder already exists")
