# Q1. Write a program that asks the user for their name and age, then prints a
# sentence like

name = input("Enter your name: ")
age = input("Enter your age: ")
print("Hello ", name,",  You are ", age, " years old!")

# Q2. Take two numbers as input from the user and print their sum, difference,
# product, and quotient ?

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("Sum of", a, "and", b, "is", a + b)
print("Difference of", a, "and", b, "is", a - b)
print("Product of", a, "and", b, "is", a * b)
print("Quotient of", a, "and", b, "is", a / b)

# Q3.  Ask the user to enter two integers and one float. Convert them all to floats
# and print their average ?

c = int(input("Enter first integer: "))
d = int(input("Enter second integer: "))
e = float(input("Enter a float: "))
average = (float(c) + float(d) + e) / 3
print("Average of", c, ",", d, "and", e, "is", average)

# Q4.  The user enters a string containing a number (e.g., ). Convert it to:Q4 "45"
# • an integer
# • a float
# • a string again
# Print all three values with their types.

f = input("Enter a string containing a number: ")
g = int(f)
h = float(f)
i = str(f)
print("Integer value:", g, "Type:", type(g))
print("Float value:", h, "Type:", type(h))
print("String value:", i, "Type:", type(i))

# Q5.  Evaluate and print the result of the following expression:
# x = 10 + 3 * 2 ** 2
# Based on what you learnt in the lecture explain why the output is what it is.

x = 10 + 3 * 2 ** 2
print("Result of the expression 10 + 3 * 2 ** 2 is:", x)
# Explanation: The expression is evaluated based on the order of operations (PEMDAS/BODMAS). First, the exponentiation is performed (2 ** 2 = 4), then multiplication (3 * 4 = 12), and finally addition (10 + 12 = 22). Therefore, the output is 22.   

# Q6. Write a program to SWAP  values of two numbers entered by the user.

j = int(input("Enter first number: "))
k = int(input("Enter second number: "))
print("Before swapping: j =", j, "k =", k)
# Swapping the values
j, k = k, j
print("After swapping: j =", j, "k =", k)

# Q7. Ask the user for a temperature in Celsius (string input). Convert it to , then calculate and print temperature in Fahrenheit.
# Conversion formula: F ahrenheitT emp = (CelsiusT emp ∗ (9/5)) + 32  

celsius_temp = input("Enter temperature in Celsius: ")
fahrenheit_temp = (float(celsius_temp) * (9/5)) + 32
print("Temperature in Fahrenheit:", fahrenheit_temp)

# Q8. Take the radius ( ) as user input and print the area.Q8 r
# Use the formula: Area= π * r^2 (value of π = 3.14)

r = float(input("Enter the radius: "))
area = 3.14 * r ** 2
print("Area of the circle with radius", r, "is", area)

# Q9.  Ask the user for: Principal (P), Rate (R), Time (T). Convert all to float and
# compute simple interest:
# SI = (P ∗ R ∗ T )/100

P = float(input("Enter principal amount: "))
R = float(input("Enter rate of interest: "))
T = float(input("Enter time in years: "))
SI = (P * R * T) / 100
print("Simple Interest is:", SI)

# Q10.  Take a decimal number as input (like 45,78) and output its:
# • integer part - 45
# • fractional part - .78

decimal_number = float(input("Enter a decimal number: "))
integer_part = int(decimal_number)
fractional_part = decimal_number - integer_part
print("Integer part:", integer_part)
print("Fractional part:", fractional_part)
