val1 = int(input("Enter value of val1 :"))
val2 = int(input("Enter value of val2 :"))

print("before swaping")
print (val1) #100
print (val2)#200

val1=val1+val2
val2=val1-val2
val1=val1-val2

print("After swaping")
print(val1)
print(val2)