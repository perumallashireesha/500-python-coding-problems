count=int(input("how many numbers?"))
total=0
for i in range(count):
    num=int(input("enter a number:"))
    total=total+num
average=total/count
print("average:",average)