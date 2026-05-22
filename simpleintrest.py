     ########################       print 1 to 5 tables by nexted loops       #####################

"""for i in range(1,6):
    for j in range(1,11):
        print(f"{i}x{j}={i*j}")"""


"""x="dog"
y="cat"
print(x*4)"""

"""print("hey my name is sujitha vasireddy \t Iam a btech student")"""
#doG="stvh"
#print(doG)"""



        #############  countinue    #######################
"""candies=10
for i in range(candies):
    print("distribute for your fiends.")                    #############   practice   ########################
    if candies-i==5:
        ("Only 5 candies are left save it for later,")
        break """


"""for eachpass in range(4):
    print("You are alive.")"""

"""number = 2
exponent = 3
product = 1
for eachpass in range(exponent):    ###########  ikkada manam range lo exponent eccham kadha dhani value entha '3' amtey 3 time 
    product=product*number           ##########  repete avthadhi ani dhanne 3tyms loop avthadhi antunnam.ah 3tyms loop avthuntey kindha statements 
    print(product) """           ############      (or) code execute avthadhi 


"""product=1
for count in range(1,5):             ##############  in the above code range ki,, verediff variable use same aah variable ne rangr lo pettam  
    product=product*count           ######   but ikkada anni tyms loop avvalo direct ga range lone ichesam

print(product)"""


#######################  Sum of two numbers      #########################

"""a=int(input("enter lower bound:"))
b=int(input("enter upper bound:"))
sum=0
for number in range(a,b):
    sum=sum+number
    print(sum)"""

    
"""a=list(range(4))
print(a)"""


##############         sum of even numbers    ##############

"""a=int(input("eneter starting number:"))
b=int(input("eneter 2nd number:"))
c=int(input("eneter 3rd number:"))
Sunofnumbers=0
for i in range(a,b,c):
    Sunofnumbers+=i
    print(Sunofnumbers)"""


#for count in range(5):
   # print(count+1,end=)"""

"""for count in range(1,4):
    print(count,end="")"""

"""for count in range(1,6,2):
    print(count,end="")"""


"""for count in range(6,1,-1):
    print(count,end="")"""

"""name="Sujitha"
for i in range(1,101):           ##########    every tym remember that; range ni eyppudu oka variable lo pettukovali like ikaada manam i lo pettukunnatlu
   ### print(i,name)"""


############ simple intrest 

"""
startBalance=float(input("Enter the Investment Amount:"))
years= int(input("Enter the Number of Years:"))
rate=int(input("Enter the rate as a %:"))
#Now convert the rate into the decimal value:
rate=rate/100
#initilize the accoumulater for the intrest:
totalInterest=0.0
print("%4s%18s%10s%16s" % \
        ("Year","Starting balance",
        "Interest","Ending balance"))
for year in range(1,years+1):
    interest=startBalance*rate
    endBalance=startBalance+interest 
    print("%4d%18.2f%10.2f%16.2f" % \
            (year,startBalance,interest,endBalance))
    startBalance=endBalance
    totalInterest +=interest

print("ending balance:$%0.2f"% endBalance)
print("total interest earned:$%0.2f"% totalInterest)
"""





#######################  CHAT GPT   #######################

startBalance = float(input("Enter the Investment Amount: "))
years = int(input("Enter the Number of Years: "))
interest_per_day = float(input("Enter interest per day (in rupees): "))

days_in_year = 365
totalInterest = 0.0

print("%4s%18s%10s%16s" %
      ("Year", "Starting balance", "Interest", "Ending balance"))

for year in range(1, years + 1):
    interest = interest_per_day * days_in_year
    endBalance = startBalance + interest

    print("%4d%18.2f%10.2f%16.2f" %
          (year, startBalance, interest, endBalance))

    startBalance = endBalance
    totalInterest += interest

print("Ending balance: ₹%.2f" % endBalance)
print("Total interest earned: ₹%.2f" % totalInterest)





