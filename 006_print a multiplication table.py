n=int(input("enter a number:"))
for i in range(1,11):
   result=n*i
   print(n,"*",i,"=",result)

#or

n=int(input("enter the number:"))
i=1
while(i<=10):
   result=n*i
   print(n,"*",i,"=",result)
   i+=1