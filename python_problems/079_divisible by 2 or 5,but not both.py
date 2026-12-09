n=int(input("enter Number:"))
for i in range(1,n+1):
    if(i%2==0 and i%5!=0) or (i%5==0 and i%2!=0):
        print(i,end=" ")

    