
# Python for AI - Learning Journey
# Topic 04: Loops in Python


# 1. FOR LOOP

print("--- Basic For Loop ---")

for i in range(5):
    print("Hello Python")


# 2. FOR LOOP WITH RANGE

print("\n--- For Loop with Range ---")

for i in range(1, 6):
    print(i)


# 3. FOR LOOP WITH STRINGS

print("\n--- Loop Through a String ---")

name = "Ahmar"

for character in name:
    print(character)


# 4. FOR LOOP WITH A LIST

print("\n--- Loop Through a List ---")

languages = ["Python", "Dart", "JavaScript", "Kotlin"]

for language in languages:
    print(language)


# 5. WHILE LOOP

print("\n--- Basic While Loop ---")

number = 1

while number <= 5:
    print(number)
    number += 1


# 6. BREAK STATEMENT

print("\n--- Break Statement ---")

for i in range(1, 10):

    if i == 5:
        break

    print(i)


# 7. CONTINUE STATEMENT

print("\n--- Continue Statement ---")

for i in range(1, 6):

    if i == 3:
        continue

    print(i)


# 8. ELSE WITH LOOPS

print("\n--- Else with For Loop ---")

for i in range(1, 4):
    print(i)
else:
    print("Loop completed")



# 9. MULTIPLICATION TABLE

print("\n--- Multiplication Table ---")

number = 5

for i in range(1, 11):
    print(number, "x", i, "=", number * i)


# 10. LOOP THROUGH A DICTIONARY

print("\n--- Loop Through a Dictionary ---")

developer = {
    "name": "Ahmar",
    "skill": "Flutter",
    "experience": 3
}

for key in developer:
    print(key, ":", developer[key])


# 11. PRACTICAL EXAMPLE: SUM OF NUMBERS

print("\n--- Sum of Numbers ---")

total = 0

for i in range(1, 6):
    total += i

print("Total:", total)


# END OF LESSON 04
