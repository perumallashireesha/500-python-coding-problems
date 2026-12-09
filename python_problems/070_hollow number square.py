n=int(input("enter N:"))
for i in range(n):
    for j in range(n):
        if(i==0 or i==n-1):
            print(j+1,end=" ")
        elif(j==0):
            print(1,end=" ")
        elif(j==n-1):
            print(n,end=" ")
        else:
            print(" ",end=" ")
    print( )