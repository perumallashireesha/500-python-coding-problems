text=input("enter text:")
upper=0
lower=0
for ch in text:
    if(ch.islower()):
        lower+=1
    elif(ch.isupper()):
        upper+=1
print("uppercase letters:",upper)
print("lowercase letters:",lower)