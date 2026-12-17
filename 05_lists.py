
# Python for AI - Learning Journey
# Topic 05: Lists


# 1. CREATING LISTS

print("--- Creating Lists ---")

languages = ["Python", "Dart", "JavaScript", "Kotlin"]
numbers = [10, 20, 30, 40, 50]
mixed_list = ["Ahmar", 23, 5.9, True]

print(languages)
print(numbers)
print(mixed_list)


# 2. ACCESSING LIST ELEMENTS

print("\n--- Accessing Elements ---")

print("First:", languages[0])
print("Second:", languages[1])
print("Last:", languages[-1])


# 3. UPDATING LIST ELEMENTS

print("\n--- Updating Elements ---")

languages[1] = "Flutter"
print(languages)


# 4. ADDING ELEMENTS

print("\n--- Adding Elements ---")

languages.append("Java")
print("Append:", languages)

languages.insert(1, "C++")
print("Insert:", languages)

languages.extend(["Swift", "Go"])
print("Extend:", languages)


# 5. REMOVING ELEMENTS

print("\n--- Removing Elements ---")

languages.remove("C++")
print("Remove:", languages)

languages.pop()
print("Pop:", languages)

del languages[0]
print("Del:", languages)


# 6. LIST LENGTH

print("\n--- List Length ---")

numbers = [10, 20, 30, 40, 50]

print("Length:", len(numbers))


# 7. LIST SLICING

print("\n--- List Slicing ---")

print("First Three:", numbers[0:3])
print("From Second:", numbers[1:])
print("First Two:", numbers[:2])
print("Last Two:", numbers[-2:])


# 8. CHECKING ELEMENTS

print("\n--- Checking Elements ---")

print("20 Exists:", 20 in numbers)
print("100 Exists:", 100 in numbers)


# 9. LOOPING THROUGH LISTS

print("\n--- Looping Through Lists ---")

for number in numbers:
    print(number)


# 10. USEFUL LIST METHODS

print("\n--- Useful List Methods ---")

values = [40, 10, 30, 20, 50]

print("Original:", values)

values.sort()
print("Sorted:", values)

values.reverse()
print("Reversed:", values)

print("Minimum:", min(values))
print("Maximum:", max(values))
print("Sum:", sum(values))

print("Count:", values.count(20))
print("Index:", values.index(30))


# 11. COPYING A LIST

print("\n--- Copying Lists ---")

original = ["Python", "Dart", "JavaScript"]
copied = original.copy()

copied.append("Kotlin")

print("Original:", original)
print("Copied:", copied)


# 12. CLEARING A LIST

print("\n--- Clearing Lists ---")

temporary_list = [1, 2, 3, 4]

temporary_list.clear()

print(temporary_list)


# END OF LESSON 05
