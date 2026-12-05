# Operators 

print (1 + 3)  # ' + ' is an Operator & (1, 3) are operands.

# -> Arithmetic Operators
# operators = ['+', '-', '*', '/', '%', '**', '//']

x = 5
y = 10

print(x + y)  # Addition
print(x - y)  # Subtraction
print(x * y)  # Multiplication
print(x / y)  # Division
print(x % y)  # Modulus
print(x ** y) # Exponentiation
print(x // y) # Floor Division

# -> Relational Operators
# operators = ['==', '!=', '>', '<', '>=', '<=']

a = 10
b = 20

print(a == b)  # Equal to                    # False
print(a != b)  # Not equal to                # True
print(a > b)   # Greater than                # False
print(a < b)   # Less than                   # True
print(a >= b)  # Greater than or equal to    # False
print(a <= b)  # Less than or equal to       # True

# -> Assignment Operators
# operators = ['=', '+=', '-=', '*=', '/=', '%=', '**=', '//='] 

c = 10
print("c =", c)  # 10 

c += 5  # equivalent to c = c + 5
print("c += 5 ->", c ) # 15 

c -=3  # equivalent to c = c - 3
print("c -= 3 ->", c) # 12  

c *= 2  # equivalent to c = c * 2
print("c *= 2 ->", c) # 24  

c /= 4  # equivalent to c = c / 4
print("c /= 4 ->", c) # 6.0 

c %= 4  # equivalent to c = c % 4
print("c %= 4 ->", c) # 2.0 

c **= 3  # equivalent to c = c ** 3
print("c **= 3 ->", c) # 8.0      

# -> Logical Operators
# operators = ['and', 'or', 'not']

e = 10
f = 20
g = 5

# AND 
print(e > g and f > e)  # True

# OR
print(e > f or f > g)  # True

# NOT
print(not(e > f))  # True   

# Operator Precedence
# 1. Parentheses () 
# 2. Exponentiation **
# 3. Multiplication *, Division /, Floor Division //, Modulus %
# 4. Addition +, Subtraction -
# 5. Bitwise shift operators <<, >>
# 6. Bitwise AND &
# 7. Bitwise XOR ^
# 8. Bitwise OR |
# 9. Comparison operators ==, !=, >, <, >=, <=
# 10. not
# 11. and
# 12. or
# assignment operators =, +=, -=, *=, /=, %=, **=, //=