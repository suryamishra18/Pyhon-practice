"""a=int(input("Enter a number: "))
sum=0
for i in range(1, a+1):
    sum=sum+i
print(sum)
"""
"""a=input("Enter a name: ")
b=0
for i in a:
    if i in "aeiouAEIOU":
        b=b+1
print("Number of vowels in the name:", b)
"""
"""
a=int(input("Enter a number: "))
for i in range(1, a+1):
    for j in range(1, i):
        print("*", end=" ")
    print()
"""
"""
a=int(input("Enter a number: "))
for i in range(a,0,-1):
    for j in range(i):
        print("*", end=" ")
    print()

a = int(input("Enter the number of rows: "))

for i in range(1, a + 1):
    for j in range(a - i):
        print(" ", end="")
    for k in range(i):
        print("*", end=" ")
        
    print() """
"""

a=int(input("Enter a number of rows of diamond:"))
for i in range(1,a+1):
    for j in range(a-i):
        print(" ", end="")
    for k in range(2*i-1):
        print("*", end="")
    print()
for i in range(a,0,-1):
    for j in range(a-i):
        print(" ", end="")
    for k in range(2*i-1):
        print("*", end="")
    print()"""


while True:
    print("\nSelect a pattern to print:")
    print("1. Right-angled triangle")
    print("2. Inverted triangle (left-aligned)")
    print("3. Inverted triangle (right-aligned)")
    print("4. centered triangle")
    print("5. Solid Diamond")
    print("6. Hollow Diamond")
    print("7. Exit")

    choice = input("Enter your choice (1-7): ")
    if choice == '7':
        print("great practice session! See you next time!")
        break
    if choice in ['1', '2', '3', '4', '5', '6']:
        rows = int(input("Enter the number of rows: "))
        if choice == '1':
            for i in range(1, rows + 1):
                print("* " * i)
        elif choice == '2':
            for i in range(rows, 0, -1):
                print("* " * i)
        elif choice == '3':
            for i in range(rows, 0, -1):
                print(" " * (rows - i) + "* " * i)
        elif choice == '4':
            for i in range(1, rows + 1):
                print(" " * (rows - i) + "* " * i)
        elif choice == '5':
            for i in range(1, rows + 1):
                print(" " * (rows - i) + "* " * (2 * i - 1))
            for i in range(rows - 1, 0, -1):
                print(" " * (rows - i) + "* " * (2 * i - 1))
        elif choice == '6':
            for i in range(1, rows + 1):
                if i == 1:
                    print(" " * (rows - i) + "*")
                else:
                    print(" " * (rows - i) + "*" + " " * (2 * (i - 1) - 1) + "*")
            for i in range(rows - 1, 0, -1):
                if i == 1:
                    print(" " * (rows - i) + "*")
                else:
                    print(" " * (rows - i) + "*" + " " * (2 * (i - 1) - 1) + "*")
    else:
        print("Invalid choice. Please try again.")
    