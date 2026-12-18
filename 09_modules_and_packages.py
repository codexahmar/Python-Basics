
# 09 - Modules and Packages

# ==========================================
# 1. Importing Built-in Modules
# ==========================================

import math
import random
import datetime

print("\n--- Math Module ---")

print("Square root:", math.sqrt(25))
print("Power:", math.pow(2, 3))
print("Pi:", math.pi)

print("\n--- Random Module ---")

print("Random number:", random.randint(1, 100))
print("Random choice:", random.choice(["Python", "Flutter", "AI"]))

print("\n--- Datetime Module ---")

current_time = datetime.datetime.now()

print("Current date and time:", current_time)
print("Current year:", current_time.year)


# ==========================================
# 2. Importing Specific Functions
# ==========================================

from math import factorial

print("\n--- Specific Import ---")

print("Factorial of 5:", factorial(5))


# ==========================================
# 3. Importing with an Alias
# ==========================================

import random as rd

print("\n--- Import Alias ---")

print("Random number:", rd.randint(1, 10))


# ==========================================
# 4. Importing an External Package
# ==========================================

import requests

print("\n--- Requests Package ---")

response = requests.get("https://jsonplaceholder.typicode.com/todos/1")

print("Status code:", response.status_code)
print("Response data:", response.json())
