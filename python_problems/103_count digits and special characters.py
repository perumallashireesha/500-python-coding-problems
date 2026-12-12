text=input("enter a text:")
countdigits=0
countspecial=0
for ch in text:
    if(ch.isdigit()):
        countdigits+=1
    elif not (ch.isalnum() and ch!=" "):
        countspecial+=1
print("number of digits:",countdigits)
print("number of special characters:",countspecial)

#without built in functions
text=input("enter a text:")
digits=0
special=0
for ch in text:
    if("0"<=ch<="9"):
        digits+=1
    elif not("a"<=ch<="z" or "A"<=ch<="Z" or ch==" "):
        special+=1
print("number of digits:",digits)
print("number of special characters:",special)