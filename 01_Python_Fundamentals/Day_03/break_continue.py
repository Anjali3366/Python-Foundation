
# ==========================================
# Python Foundation
# Day 03 - Break and Continue
# ==========================================


# 1. Break Statement

print("========== BREAK STATEMENT ==========")

for i in range(1, 11):

    if i == 5:
        break

    print(i)


# 2. Continue Statement

print("\n========== CONTINUE STATEMENT ==========")

for i in range(1, 11):

    if i == 5:
        continue

    print(i)


# 3. Skip Even Numbers Using Continue

print("\n========== SKIP EVEN NUMBERS ==========")

for i in range(1, 21):

    if i % 2 == 0:
        continue

    print(i)


# 4. Stop Loop at 15 Using Break

print("\n========== STOP AT 15 ==========")

for i in range(1, 21):

    if i == 15:
        break

    print(i)


# 5. Skip Multiples of 3 and Stop at 17

print("\n========== BREAK AND CONTINUE TOGETHER ==========")

for i in range(1, 21):

    if i % 3 == 0:
        continue

    if i == 17:
        break

    print(i)


# 6. Break in While Loop

print("\n========== BREAK IN WHILE LOOP ==========")

i = 1

while i <= 10:

    if i == 6:
        break

    print(i)
    i += 1


# 7. Continue in While Loop

print("\n========== CONTINUE IN WHILE LOOP ==========")

i = 0

while i < 10:

    i += 1

    if i == 5:
        continue

    print(i)


# ==========================================
# End of Break and Continue
# ==========================================
