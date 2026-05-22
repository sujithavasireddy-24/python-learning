# PT-1

"""N=int(input("Enter N avlue:"))
if N%2==0:
    print(f"{N} is Even NUmber.")
else:
    print(f"{N} is odd Number.")"""




# Find largest of Two Numbers:

"""N1=int(input("Enter N1 value:"))
N2=int(input("Enter N2 value:"))
if N1>N2:
    print(f"{N1} is greater than {N2}")
elif N2>N1:
    print (f"{N2} is greater than {N1} ")
else:
    print("Undefind both are equal")"""




# Count number of digits in a number:

"""N = int(input("Enter N value:"))
if N ==0:
    print("1 digit.")

else:
    count=0
    while N>0:
        N=N//10
        count+=1
    print(count)"""




# Sum of digits in a number
"""N=int(input("Enter N value:"))
sum=0
while N>0:
    digit=N%10
    sum+=digit
    N=N//10
print(sum)"""




# Count no of digits in a number:

"""N=int(input("Enter N value:"))
count=0
while N>0:
    N=N//10
    count+=1
print(count)"""




# Sum of digits:

"""N=int(input("Enter N value:"))
sum=0
while N>0:
    digits=N%10
    sum+=digits
    N=N//10
print(sum)"""




# Reverse a number:

"""N=int(input("Enter N value:"))
rev=0
while N>0:
    digit=N%10
    rev=rev*10+digit
    N=N//10
print(rev)"""




# Check the Number is Palindrome or not:

"""N=int(input("Enter N value:"))
rev=0
temp=N
while N>0:
    digit=N%10
    rev=rev*10+digit
    N=N//10
if rev==temp:
    print(f"The Number {temp} is Palendrome.")
else:
    print(f"The Number {temp} is Not palendrome.")"""




# Positive , Negative or Zero

"""N=int(input("Enter N value:"))
if N>0:
    print("The Number is Positive.")
elif N<0:
    print("The Number is Negative.")
else:
    print("The Number is Zero.")"""




# Smallest of 3 Numbers:

"""N1=int(input("Enter N1 value:"))
N2=int(input("Enter N2 value:"))
N3=int(input("Enter N3 value:"))
if N1==N2 and N2==N3:
    print("All are same")
elif N1<N2 and N1<N3:
    print("N1 is smaller.")
elif N2<N1 and N2<N3:
    print("N2 is smaller")
else:
    print("N3 is smaller")"""




# Product of digits

"""N=int(input("Enter N value:"))
product=1
while N>0:
    digit=N%10
    product*=digit
    N=N//10
print(product)"""




# Check leap year or Not

"""N=int(input("Enter any year:"))
if N%400==0 or N%4==0 and N %100!=0:
    print("leap year")
else:
    print("Not Leap year.")"""




# Why a loop is needed to COUNT  no of digits in a number :

""" Mainly loop is used to repeat the process. So hear in the "counting the digits in a number " we are removing the last digit the number and storing it in the another variable . so for this process we used the loop
A number can have many digits

We cannot remove all digits at once

We can remove only ONE digit at a time

So we must repeat the same steps again and again
👉 That repetition is why a loop is needed"""
"""A number can have many digits

We cannot remove all digits at once

We can remove only ONE digit at a time

So we must repeat the same steps again and again
👉 That repetition is why a loop is needed"""





# Prime or Not

"""N=int(input("Enter N value:"))
if N<=1:
    print("Not Prime.")
else:
    is_prime=True
    for i in range(2,N):
        if N%i==0:
            is_prime=False
            break
    if is_prime:
        print("Prime.")
    else:
        print("NotPrime")"""




# Factorial of a number 

N=int(input("Enter N value:"))
fact=1
for i in range(1,N+1):
    fact=fact*i
print(fact)      




# Fibonacci series:

# n=int(input("Enter no of terms:"))
# a=0
# b=1
# for i in range(n+1):
#     print(a,end="")
#     c=a+b
#     a=b
#     b=c




# Armstrong Number:
# n=int(input("Enter any number:"))
# temp=n
# count=0
# while n>0:
#     n=n//10
#     count+=1
# digits=count
# N=temp
# arm=0
# while N>0:
#     a=N%10
#     arm=arm+a**digits
#     N=N//10
# if arm==temp:
#     print("Armstrong")
# else:
#     print("NotArmstrong")





# Perfect Number:
# n=int(input("Enter any value:"))
# sum=0
# for i in range(1,n):
#     if n%i==0:
#         print(f"These are the factors of {n} :{i}")
#         sum+=i
# if sum==n:
#     print("Perfect Number")
# else:
#    print("Not Perfect Number")




# Strong Number:

# n=int(input("Enter any value:"))
# sum=0
# temp=n
# while n>0:
#     digit=n%10
#     fact=1
#     for i in range(1,digit+1):
#         fact*=i
#     n=n//10
#     sum+=fact
# if sum==temp:
#     print("Strong Number") 
# else:
#     print("Not StrongNumber")




# Prime Numbers b/w 1 to N:

# n=int(input("Enter any value"))
# for i in range(2,n+1):
#     is_prime=True
#     for num in range(2,i):
#         if i%num==0:
#             is_prime=False
#             break
#     if is_prime:
#         print(i)




# Find GCD of two numbers :

"""a,b=map(int,input("Enter numbers separeted by ',' :").split(","))
GCD=1
for i in range(1,min(a,b)+1):
    if a%i==0 and b%i==0:
        GCD=i
print(GCD)"""
        


