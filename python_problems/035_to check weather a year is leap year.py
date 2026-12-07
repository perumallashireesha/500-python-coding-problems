n=int(input("enter the number:"))
if(n%4==0 ):
    print("it is a leap year")
elif(n%400):
    print("it is a leap year")
elif(n%100):
    print("it is not a leap year")
else:
    print("it is not a leap year")