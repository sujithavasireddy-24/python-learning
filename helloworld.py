#perfect Number

n=int(input("Enter any value:"))
sum=0
i=1
while i<n:
    if n%i==0:
        sum+=i
    i+=1
if sum==n:
    print("perfect Number")
else:
    print("Not perfect number")

    
