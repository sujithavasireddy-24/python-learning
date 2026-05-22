"""  num=(input("Enter Three Numbers:"))
X,Y,Z=num.split(".")
a=int(X)
b=int(Y)
c=int(Z)
greatest=""
if a>b:
    if a>c:
        greatest=a

    else:
        greatest=c
elif b>a:
    if b>c:
        greatest=b
    else:
        gratest=c
elif c>a:
    if c>b:
        gratest=c
    else:
        greatest= b 
print(greatest)  """                            


#//////largest of numbers: ///////

"""a= (input("enter three numbers:"))
A,B,C=a.split(",")
num1=int(A)
num2=int(B)
num3=int(C)
largestnum=0
if num1>num2:
    if num1>num3:
        largestnum=num1
    else:
        largestnum=num3             ## Unnecessary extra conditions
elif num2>num3:
    if num2>num1:
        largestnum=num2
    else:
            largestnum=num1
elif num3>num1:
    if num3>num2:
        largestnum=num3
    else:
            largestnum=num2
print(largestnum) """


a = input("Enter three numbers (comma separated): ")
A, B, C = a.split(",")

num1 = int(A)
num2 = int(B)
num3 = int(C)

if num1 >= num2:
    if num1 >= num3:
        largest = num1
    else:
        largest = num3
else:
    if num2 >= num3:
        largest = num2
    else:
        largest = num3

print("Largest number is:", largest)
