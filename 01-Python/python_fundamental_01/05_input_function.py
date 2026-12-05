# Syntax: input([prompt])

name = input("Enter your name: ")
print("name")
print(type(name))  # Output: <class 'str'>

# We can use type conversion functions to convert the input to other data types if needed.  

#Program to add 2 number entered by users 
e = int(input("Enter first number: "))
f = int(input("Enter second number: ")) 

print (e + f)  # Output: sum of a and b

print ("------------------------------------")

# WAP that takes input of 2 numbers (a & b) and print the average?

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

avg = (a + b) / 2
print("Average of", a, "and", b, "is", avg)
