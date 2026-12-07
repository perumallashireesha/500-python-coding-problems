#a strong number is sum of factorials of its digits equal to original number
#ex:145=1!+4!+5!=145
n=int(input("enter the number:"))
original=0
total=0
while(n>0):
    digit=n%10
    fact=1
    i=1
    while(i<=digit):
        fact=fact*i
        i=i+1
    total=total+fact
    n=n//10
if(total==original):
    print("strong number")
else:
    print("not a strong number")

