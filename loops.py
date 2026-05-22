
               ##########  While Loop  ##############


     

"""a=0
while a<11:
    print("sujitha",a)
    a+=1"""


"""passward=""
while passward!="sujitha":
    passward=input("enter passward:")
   
    print("You are accessed.")"""



##  

"""count=1
while count<=10:
    
    print(count,"I love u")
    count+=1"""


"""n=int(input("give number:"))
i=1
sum=0
while i<=n:
   
    sum=i+sum
    i+=1
print(sum)"""


#############################     Print any table using While loop and For loop              #######################################

"""N=int(input("Enter number:"))
i=1
while i<=10:
    i+=1
    print(f"{N}x{i}={N*i}")"""
   

"""N=int(input("Enter Number:"))
for i in range(1,11):
    print(f"{N}x{i}={N*i}")"""



####################            Print Even Numbers From 1 to N                #######################################


"""N=int(input("Enter Number:"))
i=0
while i<=N:
    if i%2==0:
        print(i)
    i+=1"""




###  1.. Print Numbers form 1 to N   ######   4/12/25

"""N = int(input("Enter N Value:"))
print(f"the numbers form 1 to {N}")
for i in range(1,N+1):
    print(i)"""


#######  2.. ptint numbers form N to 1  ###########

"""n= int(input("Enter n value:"))
for i in range(n,0,-1):
    print(i)"""


     
########## 3.. Print even numbers from 1 to N   """""
"""n=int(input("Enter N value:"))
print("The even numbers from 1 to n are :")

for i in range(1,n+1):
    if i % 2==0:
        print(i)"""
        



############ 4... Print odd numbers from 1 to N  ##########

"""n= int(input("Enter N value:"))
print("The odd numbers numbers from 1 to N are:")
for i in range(1,n+1):
    if i%2!=0:
        print(i)"""


########## 5... Print the sum of numbers from 1 to N  ####

"""N= int(input("Enter N value:"))
print("Sum of Numbers from 1 to N is :")
sum=0
for i in range(1,N+1):
    sum+=i
print(sum)"""

######## 6... Print the sum of even numbers from 1 to N  #######

"""N = int(input("Enter N value:"))
print("The sum of even numbers from 1 to N is :")
sum=0
for i in range(1,N+1):
    if i%2==0:
        sum+=i
print(sum)"""

########   7.. Print the sum of odd numbers from 1 to N   #####

"""n= int(input("Enter n value:"))
print("The sum of odd numbers from 1 to n are :")
sum=0
for i in range(1,n+1):
    if i%2!=0:
        sum+=i
print(sum)"""


###########  8... Print the multiplication table of a number   ############

"""n=int(input("Enter n value:"))
print(f"The Multiplication of {n}:")
for i in range(1,11):
    mul=n*i
    print(f"{n}*{i}={mul}")"""



############  9...  Count how many numbers between 1 to N are divisible by 3

"""N=int(input("Enter n value:"))
print("The numbers b/w 1 to N and That are divisible by 3 are:")
count=0
for i in range(1,N+1):
    if i%3==0:
         print(i)
         count+=1
print("count=",count)"""




##############  10..Print all numbers divisible by 5 between A and B  ### 4/12/25

"""A=int(input("enter A value:"))
B=int(input("Enter B value:"))
print("The numbers divisible by 5 betweenA and B is:")
for i in range(A,B+1):
    if i %5==0:
        print(i)"""


                                                    ##########////////    While loop   ////////###############


############   11...  Count number of digits in a number  ################

"""N= int(input("Enter any number:"))
count=0
while N>0:
    
    count+=1
    N=N//10

print(count)"""


##############  12. Find the sum of digits of a number    ########
"""n= int(input("Enter any number:"))
sum=0
while n>0:"""


# 1. Print Numbers from 1 to 10 (for loop)

"""for i in range(1,11):
    print(i)"""

## 1. Print Numbers from 1 to 10 (while loop)

"""a=1
while a<=10:
    print(a)
    a+=1"""

# 2. Print NUmbers from 10 to 1  

"""i=10
while i>=1:
    print(i)
    i-=1"""

# 3. Print all Even numbers from 1 to 20 :

"""for i in range(1,21):
    if i%2==0:
        print(i)"""

# 4. Print all odd numbers from 1 to 20:

"""for i in range(1,21):
    if i%2!=0:
        print(i)"""

# 5. Print number "5" ten times:

"""for i in range(1,11):
    print("5")"""

# 6. Take number "n" and print its multiplication table:

"""n=int(input("Enter N value:"))
for i in range(1,11):
    print(f"{n}*{i}={n*i}")"""

# 7.TAke a number N And print numbers from 1 to N :

"""N =int(input("Enter N value:"))
for i in range(1,N+1):
    print(i)"""

# 8. Print numbers from N to 1

"""N=int(input("Enter N value:"))
for i in range(1,N+1):
    print(N)
    N-=1"""

# 9. Print sum of numbers form 1 to 10 

"""a=int(input("Enter N value:"))
sum=0
for i in range(1,a+1):
    sum+=i
print(sum)"""

# 9. Print sum of numbers form 1 to 10 (while loop)

"""a=1
sum=0
while a<=10:
    sum+=a
    a+=1"""

# 10. Print the sum of even numbers from 1 to 50.

"""n=int(input("Enter N value:"))
sum=0
for i in range(1,n+1):
    if i%2==0:
        sum=sum+i 
print(sum) """


"""tasks = []

while True:
    print("\n--- TO DO LIST ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)
        print("Task added successfully!")

    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks available.")
        else:
            print("Your Tasks:")
            for i in range(len(tasks)):
                print(i + 1, ".", tasks[i])

    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks to delete.")
        else:
            num = int(input("Enter task number to delete: "))
            if num > 0 and num <= len(tasks):
                tasks.pop(num - 1)
                print("Task deleted!")
            else:
                print("Invalid task number.")

    elif choice == "4":
        print("Exiting To-Do List. Bye!")
        break

    else:
        print("Invalid choice. Try again.")"""


import time

tasks = []

while True:
    print("\n--- TO DO LIST APPLICATION ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Set Reminder (Notification)")
    print("5. Exit")

    choice = input("Enter your choice: ")

    # ADD TASK
    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)
        print(" Task added successfully!")

    # VIEW TASKS
    elif choice == "2":
        if len(tasks) == 0:
            print(" No tasks available.")
        else:
            print(" Your Tasks:")
            for i in range(len(tasks)):
                print(i + 1, ".", tasks[i])

    # DELETE TASK
    elif choice == "3":
        if len(tasks) == 0:
            print(" No tasks to delete.")
        else:
            num = int(input("Enter task number to delete: "))
            if num > 0 and num <= len(tasks):
                removed = tasks.pop(num - 1)
                print(f"🗑 Task '{removed}' deleted!")
            else:
                print("⚠ Invalid task number.")

    # SET REMINDER (NOTIFICATION)
    elif choice == "4":
        reminder = input("Enter reminder message: ")
        seconds = int(input("Enter time in seconds: "))

        print(" Reminder set... please wait")
        time.sleep(seconds)

        print("\n NOTIFICATION ")
        print(reminder)

    # EXIT
    elif choice == "5":
        print(" Exiting To-Do List. Goodbye!")
        break

    else:
        print("⚠ Invalid choice. Try again.")



        
        
        

       

