largest=0
while True:
    num=int(input("enter number:"))
    if(num==0):
        break
    if(num>largest or largest is None):
        largest=num
if(largest is not None):
    print("largest number=",largest)
else:
    print("no numbers were entered")
