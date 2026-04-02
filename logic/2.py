phy=int(input("Enter marks for phy :"))
chem=int(input("Enter marks for chem :"))
math=int(input("Enter marks for math:"))
gender=input("Enter your gender :")

total=phy+chem+math
percentage=total/3.0

if percentage> 60 and gender=="male" :
    print("eligible for placement")
else:
    print("eligible for data entry job")    
