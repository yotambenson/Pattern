print("half pyramid pattern of stars")
#n = int(input("Enter the number of rows: "))
n = 13
for i in range(n):
    for j in range(i + 1):
        print("#", end="")
    print()