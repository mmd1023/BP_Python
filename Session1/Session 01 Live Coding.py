"""
Python Geek — Session 01 (Live Coding)
Elmos University | Semester 4051 | TA: @mmd1023 (@ElectroGeek255)
"""

# %%
# 1. Output: print(values, sep=" ", end="\n")
print("Hello, World!")
print("Python", 2026, "Elmos")
print("2026", "12", "12", sep="/")          # Custom separator
print("Loading", end="... ")                # Custom line ending
print("Done!")
print("Line 1\n\tIndented Line 2")          # \n: newline, \t: tab


# %%
# 2. Comments: # single-line | """ multi-line """ | Ctrl + / in VS Code
speed = 120  # Inline comment (unit: km/h)

"""
Multi-line comment / docstring
"""
# print("Disabled debug line")


# %%
# 3. Variables & Naming (snake_case)
name = "mmd"
age = 20
gpa = 18.75
is_ta = True

# Reassignment & 1-line swap
hp = 100
hp = 75
a, b = 10, 20
a, b = b, a
print("Swapped:", a, b)

# Invalid names (SyntaxError):
# 1st_place = 10   # starts with digit
# my-var = 5       # hyphen not allowed
# if = 42          # reserved keyword


# %%
# 4. Data Types & type(x)
x_int = 42            # int
x_float = 3.14        # float
x_str = "Python"      # str
x_bool = True         # bool (True / False)
x_none = None         # NoneType

# Check variable type with type()
print(x_int, "->", type(x_int))
print(x_float, "->", type(x_float))
print(x_str, "->", type(x_str))
print(x_bool, "->", type(x_bool))
print(x_none, "->", type(x_none))


# %%
# 5. User Input, Casting & f-strings
# input() ALWAYS returns str -> cast with int() or float()
user = input("Name: ")
age_str = input("Age: ")
print("Raw type:", type(age_str))           # <class 'str'>

age_num = int(age_str)                      # Cast str -> int
gpa_num = float(input("GPA (0-20): "))      # Cast directly
print(f"Hi {user}, next year: {age_num + 1}, GPA: {gpa_num:.2f}")

# String vs Int addition (Sparky's Trap!)
print('"5" + "3" =', "5" + "3")             # "53"
print('int("5") + int("3") =', int("5") + int("3"))  # 8


# %%
# 6. Arithmetic & String Operations
a, b = 7, 2
print("Add (+):", a + b)        # 9
print("Sub (-):", a - b)        # 5
print("Mul (*):", a * b)        # 14
print("Div (/):", a / b)        # 3.5 (always float)
print("Floor (//):", a // b)    # 3   (quotient)
print("Mod (%):", a % b)        # 1   (remainder)
print("Pow (**):", b ** 3)      # 8

# Shorthand operators: +=, -=, *=
score = 10
score += 5                      # score = score + 5 -> 15
print("Score:", score)

# String operations: + (concat) and * (repeat)
print("Py" + "thon")            # Python
print("Ha" * 3)                 # HaHaHa
print("-" * 24)

# Example: Separating digits of an integer using // and %
num = 472
ones = num % 10                 # 2
tens = (num // 10) % 10         # 7
hundreds = num // 100           # 4
print(f"Digits of {num}: {hundreds}, {tens}, {ones}")
print("Sum of digits:", hundreds + tens + ones)

# Example: Convert minutes to hours & minutes
mins = 135
print(f"{mins} min = {mins // 60}h {mins % 60}m")


# %%
# 7. Conditionals (if / elif / else) & Comparisons
# Operators: ==  !=  >  <  >=  <=
x = 10
print(x == 10, x != 5, x > 20, x < 20, x >= 10, x <= 9)

# Example A: Age check (18+)
age = int(input("Enter age: "))
if age >= 18:
    print("Access granted (18+)")
elif age >= 13:
    print("Teen mode")
else:
    print("Kids mode")

# Example B: Even or Odd (using %)
n = int(input("Enter a number: "))
if n % 2 == 0:
    print(f"{n} is Even")
else:
    print(f"{n} is Odd")

# Example C: Not Equal (!=) — Root check
username = input("Username: ")
if username != "root":
    print("Access Denied!")
else:
    print("Welcome, Root!")

# Example D: Grade Checker
grade = int(input("Score (0-20): "))
if grade >= 17:
    print("Awesome! A+")
elif grade >= 10:
    print("Passed!")
else:
    print("Try again!")


# %%
# 8. Class Challenge: Smart Cafe Cashier
customer = input("Customer name: ")
cups = int(input("Cups: "))

if cups <= 0:
    print("Invalid cup count!")
else:
    total = cups * 3
    if cups >= 3:
        total *= 0.8                        # 20% discount
        print("20% Bulk Discount Applied!")
    print(f"Hi {customer}! Receipt: ${total:.2f}")