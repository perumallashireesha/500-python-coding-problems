#if sum of each digit raised to the power of total digits equal to original number
n=int(input("enter a number:"))
sum=0
original=n
digits=0
while(n>0):
    digits=digits+1
    n=n//10
n=original
while(n>0):
    digit=n%10
    sum=sum+digit**digits
    n=n//10
if(sum==original):
    print("armstrong")
else:
    print("not armstrong")