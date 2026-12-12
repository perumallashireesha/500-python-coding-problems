text=input("enter a text:")
result=text.upper()
print(result)

#without built in functions
text=input("enter text:")
result=""
for ch in text:
    if("a"<=ch<="z"):
        result+=chr(ord(ch)-32)
    else:
        result+=ch
print(result)