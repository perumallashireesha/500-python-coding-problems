count=int(input("how many numbers:"))
largest_number=int(input("enter a number:"))
for i in range(count-1):
    num=int(input("enter number:"))

    if(num>largest_number):
        largest_number=num
print("largest number:",largest_number)
