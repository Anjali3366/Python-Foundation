
# ==========================================
# Python Foundation
# Day 02 Assignment
# Topics: Operators and Conditional Statements
# ==========================================


# Q1. Arithmetic Calculator

print("========== Q1. ARITHMETIC CALCULATOR ==========")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)

if num2 != 0:
    print("Division:", num1 / num2)
else:
    print("Cannot divide by zero.")


# Q2. Even or Odd

print("\n========== Q2. EVEN OR ODD ==========")

num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")


# Q3. Age Eligibility

print("\n========== Q3. AGE ELIGIBILITY ==========")

age = int(input("Enter your age: "))

if age >= 18:
    print("You are eligible.")
else:
    print("You are not eligible.")


# Q4. Greatest of Three Numbers

print("\n========== Q4. GREATEST NUMBER ==========")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Greatest number:", a)
elif b >= a and b >= c:
    print("Greatest number:", b)
else:
    print("Greatest number:", c)


# Q5. Marks and Grade Calculator

print("\n========== Q5. GRADE CALCULATOR ==========")

marks = float(input("Enter your marks: "))

if marks < 0 or marks > 100:
    print("Invalid marks.")

elif marks >= 90:
    print("Grade A")

elif marks >= 80:
    print("Grade B")

elif marks >= 70:
    print("Grade C")

elif marks >= 60:
    print("Grade D")

elif marks >= 40:
    print("Grade E - Pass")

else:
    print("Fail")


# Q6. Voting Eligibility

print("\n========== Q6. VOTING ELIGIBILITY ==========")

age = int(input("Enter your age: "))

citizenship = input(
    "Are you an Indian citizen? (True/False): "
).strip().lower() == "true"

if age >= 18 and citizenship:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")


print("\n========== ASSIGNMENT COMPLETED ==========")
