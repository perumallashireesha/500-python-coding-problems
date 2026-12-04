n=int(input("enter the number:"))
original=n
duplicate=0
while(n>0):
    digit=n%10
    duplicate=duplicate*10+digit
    n=n//10
if(original==duplicate):
    print(original,"is palindrome")
else:
    print(original,"is not palindrome")