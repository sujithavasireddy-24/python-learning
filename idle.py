n=int(input("Enter any number:"))
temp=n
sum=0
fact=1
while n>0:
    digit=n%10
    for i in range(1,digit+1):
        fact=fact*i
    n=n//10
sum+=fact
if fact==temp:
    print("strong")
else:
    print("Not strong")
    
    
