n=int(input("enter the number:"))
product=1
while(n>0):
    digit=n%10

    if(digit%2==0):
        product=product*digit

    n=n//10
print("product of even numbers:",product)
