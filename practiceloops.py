# n = int(input("Enter number: "))
# temp = n
# count = 0

# # count digits
# while temp > 0:
#     temp = temp // 10
#     count += 1

# temp = n
# arm = 0

# calculate armstrong sum
# while temp > 0:
#     digit = temp % 10
#     arm = arm + (digit ** count)
#     temp = temp // 10

# # check
# if arm == n:
#     print("Armstrong Number")
# else:
#     print("Not an Armstrong Number")






# # Armstrong
# n=int(input("Enter any value:"))
# temp=n
# count=0
# while n>0:
#     n=n//10
#     count+=1

# digit=count
# N=temp
# arm=0
# while N>0:
#     a=N%10
#     arm=arm+(a**digit)
#     N=N//10
# if arm==temp:
#     print("Armstrong")
# else:
#     print("Not Armstrong")


# Fibnacci series:

# n=int(input("Enter any value:"))
# a=0
# b=1
# for i in range(0,n):
#     print(a,end=",")
#     c=a+b
#     a=b
#     b=c

# Prime 

# n=int(input("Enter N value:"))
# if n<=1:
#     print("Not Prime Number")
    
# for i in range(2,n):
    
# if n%i==0:
#     is_prime=False
# if is_prime:
#     print("prime")
# else:
#     print("not prime")

# Strong Number:

# n=int(input("Enter N value:"))
# temp=n
# sum=0
# while n>0:
#     fact=1
#     digit=n%10
#     for i in range(1,digit+1):
#         fact*=i
#     sum+=fact
#     n=n//10
# if sum==temp:
#     print("Strong Number")
# else:
#     print("Not Strong Number")

# Factorial of a number:
# n=int(input("Enter any value:"))
# fact=1
# for i in range(1,n+1):
#     fact*=i
# print(fact)

# Prime numbers b/w 1 to N :
# n=int(input("Ennter any value:"))
# for num in range(2,n+1):
#     is_prime=True
#     for i in range(2,num):
#         if num%i==0:
#             is_prime=False
#             break
#     if is_prime:
#         print(num)

# a,b=map(int,input("Enter any values:").split(","))
# GCD=1
# for i in range(1,min(a,b)+1):
#     if a%i==0 and b%i==0:
#         GCD=i
# print(f"GCD={GCD}")

# Print List 

# n=[5,10,15,20]
# print(n)

# Access elements

# numbers=[10,20,30,40,50]
# print(numbers[0] , numbers[-1])

# length of list:

# names = ["Ravi","Ram","Hari","Sita","Gita"]
# print(len(names))

# Change an element

# marks=[50,60,70,80]
# marks[2]=75
# print(marks)

#Loop with List

# numbers = [2, 4, 6, 8]
# for i in numbers:
#     print(i)

#Sum of elements

# numbers = [1, 2, 3, 4, 5]
# sum=0
# for i in numbers:
#     sum+=i
# print(sum)

# Count even numbers

numbers = [10, 15, 20, 25, 30]
count=0
for i in numbers:
    if i%2==0:
        count+=1
print(count)
  



