'''n=int(input("enter the number:"))
count=0
while(n>0):
    digit=n%10
    count=count+1
    n=n//10
print(count)
'''
# 0 is also a digit but in output if u enter 0 initially it doesnt display as digit 1 thats why we does some changes
n=int(input("enter the number:"))
count=0
if(n==0):
    digit=n%10  #if u enter 00 initially it doesnt display as 2,beacuse int() removes leading zeros when converting a string into an integer, 
    count=count+1  #we can use len()
else:
    while(n>0):
        digit=n%10
        count=count+1
        n=n//10
print(count)
