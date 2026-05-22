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