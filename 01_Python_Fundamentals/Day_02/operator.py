
# ==========================================
# Python Foundation
# Day 02 - Python Operators
# ==========================================

# 1. Arithmetic Operators

print("========== ARITHMETIC OPERATORS ==========")

a = 20
b = 10

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponentiation:", a ** b)


# 2. Comparison Operators

print("\n========== COMPARISON OPERATORS ==========")

x = 15
y = 10

print("Equal:", x == y)
print("Not Equal:", x != y)
print("Greater Than:", x > y)
print("Less Than:", x < y)
print("Greater Than or Equal:", x >= y)
print("Less Than or Equal:", x <= y)


# 3. Logical Operators

print("\n========== LOGICAL OPERATORS ==========")

age = 22
has_id = True

print("AND:", age >= 18 and has_id)
print("OR:", age >= 18 or has_id)
print("NOT:", not has_id)


# 4. Assignment Operators

print("\n========== ASSIGNMENT OPERATORS ==========")

number = 10

number += 5
print("After += 5:", number)

number -= 3
print("After -= 3:", number)

number *= 2
print("After *= 2:", number)

number /= 4
print("After /= 4:", number)


# 5. Practical Example: Even or Odd

print("\n========== EVEN OR ODD ==========")

num = int(input("Enter a number: "))

if num % 2 == 0:
    print(num, "is an Even number.")
else:
    print(num, "is an Odd number.")
