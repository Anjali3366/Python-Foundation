
# ==========================================
# Python Foundation
# Day 02 - Conditional Statements
# ==========================================


# 1. Simple if Statement

print("========== SIMPLE IF ==========")

age = 20

if age >= 18:
    print("You are eligible to vote.")


# 2. if-else Statement

print("\n========== IF ELSE ==========")

number = int(input("Enter a number: "))

if number % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


# 3. if-elif-else Statement

print("\n========== IF ELIF ELSE ==========")

marks = int(input("Enter your marks: "))

if marks >= 90:
    print("Grade A")
elif marks >= 80:
    print("Grade B")
elif marks >= 70:
    print("Grade C")
elif marks >= 60:
    print("Grade D")
elif marks >= 40:
    print("Grade E")
else:
    print("Fail")


# 4. Nested if Statement

print("\n========== NESTED IF ==========")

age = int(input("Enter your age: "))

citizenship = input(
    "Are you an Indian citizen? (yes/no): "
).strip().lower()

if age >= 18:
    if citizenship == "yes":
        print("You are eligible to vote.")
    else:
        print("You must meet the citizenship requirement.")
else:
    print("You are not eligible to vote.")


# 5. Find the Greatest of Three Numbers

print("\n========== GREATEST OF THREE ==========")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Greatest number:", a)
elif b >= a and b >= c:
    print("Greatest number:", b)
else:
    print("Greatest number:", c)
