
# ==========================================
# Python Foundation
# Day 01 Assignment
# Topics: Variables, Data Types, Type Conversion
# ==========================================


# Q1. Student Information

print("========== STUDENT INFORMATION ==========")

name = "Anjali"
age = 23
course = "MCA"
college = "AKGEC"
cgpa = 7.76

print("Name:", name)
print("Age:", age)
print("Course:", course)
print("College:", college)
print("CGPA:", cgpa)


# Q2. Data Types

print("\n========== DATA TYPES ==========")

integer_value = 100
float_value = 99.5
string_value = "Python"
boolean_value = True
list_value = [10, 20, 30]

print(integer_value, type(integer_value))
print(float_value, type(float_value))
print(string_value, type(string_value))
print(boolean_value, type(boolean_value))
print(list_value, type(list_value))


# Q3. Type Conversion

print("\n========== TYPE CONVERSION ==========")

# String to Integer
num = "250"
num_int = int(num)
print("250 + 50 =", num_int + 50)

# Integer to Float
number = 45
number_float = float(number)
print("Integer to Float:", number_float)
print(type(number_float))

# Integer to String
value = 99
value_string = str(value)
print("Integer to String:", value_string)
print(type(value_string))

# String to Float
marks = "85.5"
marks_float = float(marks)
print("85.5 + 10 =", marks_float + 10)


# Q4. Simple Calculator

print("\n========== SIMPLE CALCULATOR ==========")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)

if num2 != 0:
    print("Division:", num1 / num2)
else:
    print("Division is not possible because divisor is zero.")


# Q5. Rectangle Calculator

print("\n========== RECTANGLE CALCULATOR ==========")

length = float(input("Enter rectangle length: "))
breadth = float(input("Enter rectangle breadth: "))

area = length * breadth
perimeter = 2 * (length + breadth)

print("Area of Rectangle:", area)
print("Perimeter of Rectangle:", perimeter)


# Q6. Shopping Bill

print("\n========== SHOPPING BILL ==========")

product_name = input("Enter product name: ")
price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))

total_bill = price * quantity

print("\n========== BILL RECEIPT ==========")
print("Product:", product_name)
print("Price:", price)
print("Quantity:", quantity)
print("Total Bill:", total_bill)


# Q7. Personal Introduction Generator

print("\n========== PERSONAL INTRODUCTION ==========")

person_name = input("Enter your name: ")
person_age = int(input("Enter your age: "))
city = input("Enter your city: ")
person_course = input("Enter your course: ")
dream_job = input("Enter your dream job: ")

print("\n========== MY INTRODUCTION ==========")

print(f"My name is {person_name}.")
print(f"I am {person_age} years old.")
print(f"I live in {city}.")
print(f"I am pursuing {person_course}.")
print(f"My dream job is to become a {dream_job}.")


# Q8. Data Type Explorer

print("\n========== DATA TYPE EXPLORER ==========")

a = 100
b = 99.5
c = "Python"
d = True
e = [10, 20, 30]
f = (10, 20, 30)
g = {10, 20, 30}
h = {"name": "Anjali"}

# Print values and data types

print("a:", a, type(a))
print("b:", b, type(b))
print("c:", c, type(c))
print("d:", d, type(d))
print("e:", e, type(e))
print("f:", f, type(f))
print("g:", g, type(g))
print("h:", h, type(h))

# Update second element of list
e[1] = 50
print("\nUpdated List:", e)

# Tuple is immutable
# f[1] = 50
# Uncommenting this line will cause TypeError.

print("Tuple:", f)
print("Tuples cannot be modified.")

# Add a new element to set
g.add(40)
print("\nUpdated Set:", g)

# Add a new key-value pair to dictionary
h["course"] = "MCA"
print("\nUpdated Dictionary:", h)

print("\n========== ASSIGNMENT COMPLETED ==========")
