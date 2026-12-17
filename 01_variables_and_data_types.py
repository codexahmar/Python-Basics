
# Python for AI - Learning Journey
# Topic 01: Variables, Basic Data Types & Strings


# 1. VARIABLES

name = "Ahmar"
age = 23
height = 5.9
is_developer = True

# Display variables
print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Is Developer:", is_developer)


# 2. DATA TYPES

print("\n--- Data Types ---")

print("Name:", type(name))                  # String
print("Age:", type(age))                    # Integer
print("Height:", type(height))              # Float
print("Is Developer:", type(is_developer))  # Boolean


# 3. STRING VARIABLES

language = "Python"
goal = "Learning Python for AI"

print("\n--- Strings ---")
print(language)
print(goal)


# 4. STRING MANIPULATION

text = "  learning python for ai  "

print("\n--- String Manipulation ---")

print("Original:", text)

# String Length
print("Length:", len(text))

# Convert to Uppercase
print("Uppercase:", text.upper())

# Convert to Lowercase
print("Lowercase:", text.lower())

# Capitalize First Character
print("Capitalize:", text.capitalize())

# Capitalize Every Word
print("Title:", text.title())

# Remove Spaces from Start and End
print("Strip:", text.strip())

# Replace Text
print("Replace:", text.replace("python", "AI"))

# Count Occurrences
print("Count:", text.count("n"))

# Check if String Starts With
print("Starts With:", text.strip().startswith("learning"))

# Check if String Ends With
print("Ends With:", text.strip().endswith("ai"))

# Find Position of Text
print("Find:", text.find("python"))

# Split String into a List
print("Split:", text.split())


# 5. INTEGER VARIABLES

first_number = 10
second_number = 20

print("\n--- Integers ---")
print(first_number)
print(second_number)


# 6. FLOAT VARIABLES

price = 99.99
temperature = 36.5

print("\n--- Floats ---")
print(price)
print(temperature)


# 7. BOOLEAN VARIABLES

is_learning = True
has_experience = False

print("\n--- Booleans ---")
print(is_learning)
print(has_experience)
