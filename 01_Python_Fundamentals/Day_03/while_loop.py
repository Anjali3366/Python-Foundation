
# ==========================================
# Python Foundation
# Day 03 - While Loop
# ==========================================


# 1. Basic While Loop
# Print numbers from 1 to 5

print("========== BASIC WHILE LOOP ==========")

i = 1

while i <= 5:
    print(i)
    i += 1


# 2. Print Numbers from 1 to 100

print("\n========== NUMBERS 1 TO 100 ==========")

i = 1

while i <= 100:
    print(i)
    i += 1


# 3. Print Even Numbers from 1 to 50

print("\n========== EVEN NUMBERS ==========")

i = 1

while i <= 50:
    if i % 2 == 0:
        print(i)
    i += 1


# 4. Print Odd Numbers from 1 to 50

print("\n========== ODD NUMBERS ==========")

i = 1

while i <= 50:
    if i % 2 != 0:
        print(i)
    i += 1


# 5. Multiplication Table

print("\n========== MULTIPLICATION TABLE ==========")

num = int(input("Enter a number: "))
i = 1

while i <= 10:
    print(f"{num} x {i} = {num * i}")
    i += 1


# 6. Sum of First N Natural Numbers

print("\n========== SUM OF NATURAL NUMBERS ==========")

n = int(input("Enter a number: "))
total = 0
i = 1

while i <= n:
    total += i
    i += 1

print("Sum:", total)


# 7. Factorial of a Number

print("\n========== FACTORIAL ==========")

num = int(input("Enter a number: "))
fact = 1
i = 1

if num < 0:
    print("Factorial is not defined for negative numbers.")
else:
    while i <= num:
        fact *= i
        i += 1

    print("Factorial:", fact)


# 8. Reverse a Number

print("\n========== REVERSE A NUMBER ==========")

num = int(input("Enter a number: "))
original = num
reverse = 0

if num < 0:
    print("Please enter a non-negative number.")
else:
    while num > 0:
        digit = num % 10
        reverse = reverse * 10 + digit
        num = num // 10

    print("Original Number:", original)
    print("Reversed Number:", reverse)


# 9. Count Digits in a Number

print("\n========== COUNT DIGITS ==========")

num = abs(int(input("Enter a number: ")))
count = 0

if num == 0:
    count = 1
else:
    while num > 0:
        num = num // 10
        count += 1

print("Total Digits:", count)


# 10. Sum of Digits

print("\n========== SUM OF DIGITS ==========")

num = abs(int(input("Enter a number: ")))
total = 0

while num > 0:
    digit = num % 10
    total += digit
    num = num // 10

print("Sum of Digits:", total)


# 11. Find a Number Using While Loop

print("\n========== NUMBER SEARCH ==========")

secret_number = 7
guess = 0

while guess != secret_number:
    guess = int(input("Guess the number (1-10): "))

    if guess < secret_number:
        print("Too low!")
    elif guess > secret_number:
        print("Too high!")

print("Congratulations! Correct guess.")


# ==========================================
# End of While Loop Practice
# ==========================================
