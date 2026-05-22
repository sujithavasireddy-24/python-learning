 
##@  Swapping the values of the variables By Using the "Temporary Variable" :

#a=10
#b=20
#temp=a
#a=b
#b=temp
#print(f"value of a: {a} , value of b: {b}" ,sep=(""))
               
               #  " Another Process"

#a=int(input("Enter a value:"))
#b=int(input("Enter b value:"))
#temp=a               
#a=b
#b=temp
#print(f"Value of a is:{a}, Value of b is:{b}")



### Swapping the values of the variable with out using "temporary variable:"

#a=30
#b=40
#b=b+a
#a=b-a  #40
#b=b-a  #
#print(f"value of a:{a},value of b:{b}")


# OR

   ### Swapping the values of the variables using "Arithematic Operators: "

#a=int(input("enter a value:"))
#b=int(input("enter b value:"))
#a=a+b  #
#b=a-b
#a=a-
#print(f"value of a is:{a},value of b is:{b}")

   #Swapping  With Out Using 3rd variable:


#a = 5
#b = 10

#a,b=b,a

#print("After swapping: a =",a,",b=",b)