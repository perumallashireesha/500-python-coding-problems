#print numbers from 1 to 10 ,stop before 6
n=int(input("enter N:"))
for i in range(1,n+1):
    if(i==6):
        break
    print(i)