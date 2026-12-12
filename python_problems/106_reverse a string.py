text=input("enter a text:")
reverse=text[::-1]
print("reverse text:",reverse)

#Without using builtin functions
text=input("enter a text:")
reverse=""
for ch in text:
    reverse=ch+reverse
print("reversed text:",reverse)