text=input("enter a text:")
original=text
reverse=""
for ch in text:
    reverse=ch+reverse
if(original==reverse):
    print("palindrome")
else:
    print("not palindrome")