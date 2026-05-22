a=int(input("Enter 1st number:"))
b=int(input("Enter 2nd number:"))
operator=input("Enter Operator:")
if operator=="+":
    print(f"Addition of Two Numbers: {a+b}")
elif operator=="-":
    print(f"Subtration of Two Numbers: {a-b}")
elif operator=="*":
    print(f"Multiplication of Two Numbers: {a*b}")
elif operator=="/":
     print(f"division of Two Numbers: {a/b}")
else:
    print("You Entered Wrong Operator!!..")         
