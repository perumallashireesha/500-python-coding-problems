n=int(input("enter N:"))
for i in range(n,0,-1):
    for j in range(i):
        print("*",end=" ")
    print()