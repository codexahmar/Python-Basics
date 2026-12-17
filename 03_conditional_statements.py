
# Python for AI - Learning Journey
# Topic 03: Conditional Statements


# 1. IF STATEMENT

print("--- IF Statement ---")

age = 23

if age >= 18:
    print("You are an adult")


# 2. IF-ELSE STATEMENT

print("\n--- IF-ELSE Statement ---")

age = 16

if age >= 18:
    print("You are eligible to vote")
else:
    print("You are not eligible to vote")


# 3. IF-ELIF-ELSE STATEMENT

print("\n--- IF-ELIF-ELSE Statement ---")

marks = 85

if marks >= 90:
    print("Grade: A+")
elif marks >= 80:
    print("Grade: A")
elif marks >= 70:
    print("Grade: B")
elif marks >= 60:
    print("Grade: C")
else:
    print("Grade: F")


# 4. MULTIPLE CONDITIONS (AND)

print("\n--- Multiple Conditions: AND ---")

age = 23
has_license = True

if age >= 18 and has_license:
    print("You can drive")
else:
    print("You cannot drive")


# 5. MULTIPLE CONDITIONS (OR)

print("\n--- Multiple Conditions: OR ---")

is_weekend = False
is_holiday = True

if is_weekend or is_holiday:
    print("You can relax today")
else:
    print("It's a working day")


# 6. USING NOT

print("\n--- NOT Condition ---")

is_raining = False

if not is_raining:
    print("You can go outside")
else:
    print("Take an umbrella")


# 7. NESTED IF STATEMENTS

print("\n--- Nested IF Statements ---")

age = 23
has_license = True

if age >= 18:
    print("You are an adult")

    if has_license:
        print("You can drive")
    else:
        print("You need a driving license")

else:
    print("You are underage")


# 8. MULTIPLE CONDITIONS TOGETHER

print("\n--- Combined Conditions ---")

username = "ahmar"
password = "python123"
is_active = True

if username == "ahmar" and password == "python123" and is_active:
    print("Login successful")
else:
    print("Invalid credentials or inactive account")


# END OF LESSON 03
