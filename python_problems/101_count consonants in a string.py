text=input("enter text:" )
count=0
for ch in text:
    if(ch is not  "aeiouAEIOU"):
        count+=1
print("number of consonants:",count)
