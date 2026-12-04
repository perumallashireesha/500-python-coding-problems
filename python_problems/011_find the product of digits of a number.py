n=int(input("enter the number:"))
total=1
while(n>0):
    digit=n%10
    total=total*digit
    n=n//10
print("product of digits:",total)