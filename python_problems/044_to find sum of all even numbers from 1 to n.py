n=int(input("enter a number:"))
sum=0
print("even numbers are:")
for i in range(1,n+1):
    if(i%2==0):
        print(i, end=" ")
        sum=sum+i
print()
print("sum of even numbers",sum)
