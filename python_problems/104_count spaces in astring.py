#built in functions
text=input("enter a text:")
count=text.count(" ")
print("spaces:",count)

#without using built in functions
text=input("enter a text:")
count=0
for ch in text:
    if(ch==" "):
        count=count+1
print("number of spaces:",count)
