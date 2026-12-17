
# Python for AI - Learning Journey
# Topic 07: Tuples and Sets


# ==========================================
# 1. TUPLES
# ==========================================

print("--- Creating Tuples ---")

languages = ("Python", "Dart", "JavaScript", "Kotlin")
numbers = (10, 20, 30, 40, 50)

print(languages)
print(numbers)


# 2. ACCESSING TUPLE ELEMENTS

print("\n--- Accessing Elements ---")

print("First:", languages[0])
print("Second:", languages[1])
print("Last:", languages[-1])


# 3. TUPLE SLICING

print("\n--- Tuple Slicing ---")

print("First Two:", languages[:2])
print("Last Two:", languages[-2:])


# 4. TUPLE LENGTH

print("\n--- Tuple Length ---")

print("Length:", len(languages))


# 5. CHECKING ELEMENTS

print("\n--- Checking Elements ---")

print("Python Exists:", "Python" in languages)
print("Java Exists:", "Java" in languages)


# 6. TUPLE METHODS

print("\n--- Tuple Methods ---")

values = (10, 20, 30, 20, 40, 20)

print("Count:", values.count(20))
print("Index:", values.index(30))


# 7. LOOPING THROUGH TUPLES

print("\n--- Loop Through Tuple ---")

for language in languages:
    print(language)


# 8. TUPLE UNPACKING

print("\n--- Tuple Unpacking ---")

person = ("Ahmar", 23, "Python")

name, age, skill = person

print("Name:", name)
print("Age:", age)
print("Skill:", skill)


# ==========================================
# 9. SETS
# ==========================================

print("\n--- Creating Sets ---")

numbers = {10, 20, 30, 40, 40, 50}

print(numbers)  # Duplicate values are removed


# 10. ADDING ELEMENTS

print("\n--- Adding Elements ---")

numbers.add(60)
print("After Add:", numbers)

numbers.update([70, 80, 90])
print("After Update:", numbers)


# 11. REMOVING ELEMENTS

print("\n--- Removing Elements ---")

numbers.remove(20)
print("After Remove:", numbers)

numbers.discard(100)  # No error if element doesn't exist
print("After Discard:", numbers)

numbers.pop()  # Removes an arbitrary element
print("After Pop:", numbers)


# 12. SET LENGTH

print("\n--- Set Length ---")

print("Length:", len(numbers))


# 13. CHECKING ELEMENTS

print("\n--- Checking Elements ---")

print("30 Exists:", 30 in numbers)
print("100 Exists:", 100 not in numbers)


# 14. SET OPERATIONS

print("\n--- Set Operations ---")

set_a = {1, 2, 3, 4, 5}
set_b = {4, 5, 6, 7, 8}

# Union: All unique elements
print("Union:", set_a.union(set_b))

# Intersection: Common elements
print("Intersection:", set_a.intersection(set_b))

# Difference: Elements in A but not B
print("Difference:", set_a.difference(set_b))

# Symmetric Difference: Elements not common
print("Symmetric Difference:", set_a.symmetric_difference(set_b))


# 15. LOOPING THROUGH SETS

print("\n--- Loop Through Set ---")

for number in set_a:
    print(number)


# 16. CLEARING A SET

print("\n--- Clearing Set ---")

temporary_set = {1, 2, 3, 4}

temporary_set.clear()

print(temporary_set)


# END OF LESSON 07
