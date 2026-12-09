#write a python prgram accepts numbers from user and calculates their sum and stop and return sum when user enters zero
sum=0
while True:
    num=int(input("enter number:"))
    if(num==0):
        break
    sum=sum+num
print("sum=",sum)