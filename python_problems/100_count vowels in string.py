text=input("enter a text:")
count=0
for ch in text:
    if(ch in "aeiouAEIOU"):
        count+=1
print("number of vowels:",count)