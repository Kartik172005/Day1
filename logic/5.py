# character = input("Enter a character: ")

# if 'A' <= character <= 'Z':
#     print("Uppercase alphabet")
# elif 'a' <= character<= 'z':
#     print("Lowercase alphabet")
# else:
#     print("Special character")

a=ord(input("Enter any key"))

if a>=65 and a<=91:
    print("Uppercase")
elif a>=97 and a<=122:
    print("Lowercase")    
elif a>=48 and a<=57:
    print("Digit")
else:
    print("special character")