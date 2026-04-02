p_amount = int(input("Enter principal amount :")) #100000
roi = int(input("Enter Rate of interest :")) #10
time = int(input("Enter the duration of loan amount :")) #1

si =p_amount*roi*time/100
print("Simple interest=",si)