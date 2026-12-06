n=int(input("enter a number:"))
sumeven=0
sumodd=0
while(n>0):
    digit=n%10

    if(digit%2==0):
        sumeven=sumeven+digit
    else:
        sumodd=sumodd+digit
    n=n//10

print("sum of even numbers:",sumeven)
print("sum of odd numbers:",sumodd)