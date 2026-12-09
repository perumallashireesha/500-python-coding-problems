positivecount=0
negativecount=0
while True:
    num=int(input("enter N:"))
    if(num==0):
        break
    elif(num>0):
        positivecount=positivecount+1
    else:
        negativecount+=1


print("positive numbers:",positivecount)
print("negative numbers:",negativecount)
