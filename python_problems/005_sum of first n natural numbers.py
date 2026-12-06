n=int(input("enter the number:"))
count=0
i=1
while(i<=n):
    count=count+i
    i=i+1
print(count)

#or

n=int(input("enter the number:"))
total=0
for i in range(1,n+1):
    total=total+i
print(total)