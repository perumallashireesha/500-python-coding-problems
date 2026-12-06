n=int(input("enter the number:"))
i=1 #beacuase factors starting from 1
while(i<=n):#till we reach the number n
    if(n%i==0):
        print(i,end=" ")
    i=i+1