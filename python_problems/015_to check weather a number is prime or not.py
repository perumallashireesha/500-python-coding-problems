n=int(input("enter the number:"))
i=2
is_prime=True
if(n<=1):
    is_prime=False
else:
    while(i<n):
        if(n%i)==0:
            is_prime=False
            break
        i=i+1
if(is_prime):
    print(n,"is prime number")
else:
    print(n,"is not prime number")