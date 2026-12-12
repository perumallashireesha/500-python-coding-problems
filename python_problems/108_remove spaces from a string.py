text=input("enter a text:")
result=text.replace(" ","")
print("result:",result)

#without built in functions
text=input("enter text:")
result=""
for ch in text:
    if(ch!=" "):
        result+=ch
print(result)

