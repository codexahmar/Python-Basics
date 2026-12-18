
# Python for AI - Learning Journey
# Topic 08: Functions


# 1. DECLARING AND CALLING A FUNCTION

print("--- Basic Function ---")

def greet():
    print("Hello, Ahmar!")
    print("Welcome to Python for AI")

greet()


# 2. FUNCTION WITH PARAMETERS

print("\n--- Function Parameters ---")

def greet_user(name):
    print("Hello,", name)

greet_user("Ahmar")
greet_user("Ali")


# 3. FUNCTION WITH MULTIPLE PARAMETERS

print("\n--- Multiple Parameters ---")

def introduce(name, age, skill):
    print("Name:", name)
    print("Age:", age)
    print("Skill:", skill)

introduce("Ahmar", 23, "Python")


# 4. FUNCTION WITH RETURN VALUE

print("\n--- Return Value ---")

def add(a, b):
    return a + b

result = add(10, 20)

print("Result:", result)


# 5. FUNCTION WITH DEFAULT PARAMETERS

print("\n--- Default Parameters ---")

def greet(name="Guest"):
    print("Welcome,", name)

greet()
greet("Ahmar")


# 6. KEYWORD ARGUMENTS

print("\n--- Keyword Arguments ---")

def student(name, age):
    print("Name:", name)
    print("Age:", age)

student(name="Ahmar", age=23)
student(age=22, name="Ali")


# 7. FUNCTION WITH MULTIPLE RETURN VALUES

print("\n--- Multiple Return Values ---")

def calculate(a, b):
    addition = a + b
    subtraction = a - b
    multiplication = a * b

    return addition, subtraction, multiplication

add, subtract, multiply = calculate(10, 5)

print("Addition:", add)
print("Subtraction:", subtract)
print("Multiplication:", multiply)


# 8. IF-ELSE INSIDE A FUNCTION

print("\n--- Conditions Inside Functions ---")

def check_age(age):
    if age >= 18:
        return "Adult"
    else:
        return "Minor"

print(check_age(23))
print(check_age(15))


# 9. FUNCTION WITH A LOOP

print("\n--- Loop Inside Function ---")

def print_numbers(limit):
    for number in range(1, limit + 1):
        print(number)

print_numbers(5)


# 10. PRACTICAL EXAMPLE: CALCULATOR

print("\n--- Simple Calculator ---")

def calculator(a, b, operator):

    if operator == "+":
        return a + b

    elif operator == "-":
        return a - b

    elif operator == "*":
        return a * b

    elif operator == "/":
        if b != 0:
            return a / b
        else:
            return "Cannot divide by zero"

    else:
        return "Invalid operator"


print("Addition:", calculator(10, 5, "+"))
print("Subtraction:", calculator(10, 5, "-"))
print("Multiplication:", calculator(10, 5, "*"))
print("Division:", calculator(10, 5, "/"))


# END OF LESSON 08
