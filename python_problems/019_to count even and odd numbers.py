n=int(input("enter the number:"))
count_even=0
odd_count=0
while(n>0):
    digit=n%10

    if(n%2==0):
        count_even=count_even+1
    else:
        odd_count=odd_count+1
    n=n//10
print("even numbers:",count_even)
print("odd numbers:",odd_count)
