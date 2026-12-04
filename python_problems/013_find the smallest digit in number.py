n=int(input("enter the numbe:"))
smallest=n #this only works for positive integers not negative, for negative we can take 9
while(n>0):
    digit=n%10

    if(digit<smallest):
        smallest = digit
    n=n//10
print("smallest digit is:",smallest)