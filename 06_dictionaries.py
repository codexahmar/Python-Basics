
# Python for AI - Learning Journey
# Topic 06: Dictionaries


# 1. CREATING DICTIONARIES

print("--- Creating Dictionaries ---")

developer = {
    "name": "Ahmar",
    "age": 23,
    "skill": "Flutter",
    "experience": 3
}

print(developer)


# 2. ACCESSING VALUES

print("\n--- Accessing Values ---")

print("Name:", developer["name"])
print("Skill:", developer["skill"])

# Using get()
print("Age:", developer.get("age"))


# 3. ADDING NEW ITEMS

print("\n--- Adding Items ---")

developer["country"] = "Pakistan"
developer["language"] = "Python"

print(developer)


# 4. UPDATING VALUES

print("\n--- Updating Values ---")

developer["skill"] = "Python"
developer["experience"] = 4

print(developer)

# Using update()
developer.update({"skill": "Flutter & Python"})

print(developer)


# 5. REMOVING ITEMS

print("\n--- Removing Items ---")

# Using pop()
developer.pop("country")
print("After Pop:", developer)

# Using del
del developer["language"]
print("After Del:", developer)


# 6. DICTIONARY LENGTH

print("\n--- Dictionary Length ---")

print("Total Items:", len(developer))


# 7. CHECKING KEYS

print("\n--- Checking Keys ---")

print("name" in developer)
print("email" in developer)


# 8. GETTING KEYS AND VALUES

print("\n--- Keys and Values ---")

print("Keys:", developer.keys())
print("Values:", developer.values())
print("Items:", developer.items())


# 9. LOOPING THROUGH DICTIONARIES

print("\n--- Loop Through Keys ---")

for key in developer:
    print(key)

print("\n--- Loop Through Values ---")

for value in developer.values():
    print(value)

print("\n--- Loop Through Items ---")

for key, value in developer.items():
    print(key, ":", value)


# 10. NESTED DICTIONARIES

print("\n--- Nested Dictionaries ---")

students = {
    "student1": {
        "name": "Ali",
        "age": 22
    },
    "student2": {
        "name": "Ahmed",
        "age": 24
    }
}

print(students)

print("Student 1 Name:", students["student1"]["name"])
print("Student 2 Age:", students["student2"]["age"])


# 11. CLEARING A DICTIONARY

print("\n--- Clearing Dictionary ---")

temporary_data = {
    "name": "Ahmar",
    "skill": "Python"
}

temporary_data.clear()

print(temporary_data)


# END OF LESSON 06
