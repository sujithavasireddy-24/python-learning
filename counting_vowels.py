"""name=input("Enter Name:")
Name=name.lower()
a=Name.count('a')
e=Name.count('e')
i=Name.count('i')
o=Name.count('o')
u=Name.count('u')
print(f"Number of Vowels:{a+e+i+o+u}")"""


"""name=input("Enter Name:")
Name=name.lower()
a=Name.count('a')
e=Name.count('e')
i=Name.count('i')
o=Name.count('o')
u=Name.count('u')
Total=a+e+i+o+u
print(f"a={a} e={e} i={i} o={o} u={u}")"""


















#a=2
#b=34
#print(f"the addition of the numbers is:{a+b}" )

#name = "sujithaaa" 
#b=name.count('a')
#c=name.count('u')
#print(b)
#print(c)



                         #### Counting the vowels  By using  "for loop" concept:::



"""name="sujitha vasireddy"
count=0
vowels="aeiou"
for char in name:      #  loop through each character in the variable 'name'
    if char in vowels:    #  decition making::check if char in vowel 
        count+=1       #increment count
print(f"number of vowels:{count}")   """


name=input("enter name:")
vowels="aeiou"
count=0
for char in name:
    if char in vowels:
        count+=1
print(count)        















#####  Calculating the Markes 


"""maths=int(input("marks in maths:"))
english=int(input("marks in english:"))
physics=int(input("enter physics marks:"))
total=maths+english+physics
print(f"total is:{total}")

print('Average=',(maths+english+physics)/3)
percentage=(total/300)*100
if percentage>90:
    print("grade=A")
elif percentage>75:
    print("grade=b")
elif percentage>60:
    print("grade=c")
else:
    print("passed") """         





##  Code on calculation Total, Average ,and percentage of marks of the students

maths=100


