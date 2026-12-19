"""
Python Geek — Session 03 (Live Coding: Functions & Modular Design)
Elmos University | Semester 4051 | TA: mmd (@ElectroGeek255)
"""
import math

# %%
# 1. Basic Function Syntax: def name(params): ... return value
def greet(name, role="Student"):            # Default parameter
    return f"Hello {name}! Role: {role}"

print(greet("mmd", "TA"))
print(greet("Lana"))                        # Uses default role


# %%
# 2. return vs print() & Multiple Return Values
def rect_stats(w, h):
    area = w * h
    perim = 2 * (w + h)
    return area, perim                      # Returns a tuple

a, p = rect_stats(4, 5)                     # Tuple unpacking
print(f"Area = {a}, Perimeter = {p}")

# Trap: a function with only print() returns None!
def bad_double(x):
    print(x * 2)

res = bad_double(5)
print("Result of bad_double(5):", res)      # None


# %%
# 3. Scope: Local vs Global Variables
course = "Python Geek"                      # Global variable

def show_scope():
    local_msg = "Born inside function"      # Local variable
    print("Inside:", course, "|", local_msg)

show_scope()
# print(local_msg)  # NameError: local_msg does not exist outside!


# %%
# 4. Lambda Functions & Passing Functions as Arguments
square = lambda x: x ** 2
add = lambda x, y: x + y
print("lambda:", square(6), add(3, 4))

# Using lambda as a sort key (e.g., sort pairs by 2nd item)
meetings = [(1, 3), (2, 5), (4, 6), (6, 7), (5, 9)]
by_end = sorted(meetings, key=lambda m: m[1])
print("Sorted by end time:", by_end)


# %%
# 5. Example 3.1 — Generic Bisection Solver (Function as Input!)
def bisection(f, lo, hi, tol=1e-6):
    """Find root of any continuous f(x) = 0 on [lo, hi] where f(lo)*f(hi)<0."""
    if f(lo) * f(hi) > 0:
        return None
    while (hi - lo) / 2 > tol:
        mid = (lo + hi) / 2
        if f(mid) == 0:
            return mid
        elif f(lo) * f(mid) < 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2

# Solve 3 completely different equations with ONE function + lambda!
r1 = bisection(lambda x: math.exp(x) - math.cos(x) - 1, 0, 1)
r2 = bisection(lambda x: x**3 - x - 2, 1, 2)
r3 = bisection(lambda x: x**2 - 2, 1, 2)    # Computes sqrt(2)!

print(f"e^x - cos(x) - 1 = 0 -> x ≈ {r1:.6f}")
print(f"x^3 - x - 2 = 0      -> x ≈ {r2:.6f}")
print(f"x^2 - 2 = 0 (sqrt 2) -> x ≈ {r3:.6f}")


# %%
# 6. Example 3.2 — Refactoring Session 02 Algorithms into Functions
def solve_quadratic(a, b, c):
    """Return roots of ax^2 + bx + c = 0 as a formatted string."""
    d = b**2 - 4 * a * c
    if d > 0:
        return (-b + math.sqrt(d)) / (2 * a), (-b - math.sqrt(d)) / (2 * a)
    if d == 0:
        return (-b / (2 * a),)
    real, imag = -b / (2 * a), math.sqrt(-d) / (2 * a)
    return complex(real, imag), complex(real, -imag)


def min_coins(amount, coins=(100, 50, 10, 5, 2, 1)):
    """Return list of (coin, count) pairs for greedy coin change."""
    used = []
    for coin in coins:
        cnt = amount // coin
        if cnt > 0:
            used.append((coin, cnt))
            amount %= coin
    return used


def estimate_e(decimals=6):
    """Approximate Euler's number e via Taylor series."""
    threshold = 0.5 * (10 ** (-decimals))
    e_val, term, k = 1.0, 1.0, 1
    while term >= threshold:
        term /= k
        e_val += term
        k += 1
    return round(e_val, decimals)


def max_meetings(starts, ends):
    """Greedy interval scheduling: max non-overlapping meetings."""
    pairs = sorted(zip(starts, ends), key=lambda m: m[1])
    count, last_end = 0, -1
    for s, e in pairs:
        if s >= last_end:
            count += 1
            last_end = e
    return count


def dice_ways(target, faces=6):
    """Number of ways to roll sum `target` with a `faces`-sided die."""
    dp = [0] * (target + 1)
    dp[0] = 1
    for s in range(1, target + 1):
        for face in range(1, faces + 1):
            if s - face >= 0:
                dp[s] += dp[s - face]
    return dp[target]


def max_subarray_sum(arr):
    """Max contiguous subarray sum using prefix sums."""
    prefix = [0]
    for v in arr:
        prefix.append(prefix[-1] + v)
    best = arr[0]
    for i in range(len(arr)):
        for j in range(i, len(arr)):
            best = max(best, prefix[j + 1] - prefix[i])
    return best


# %%
# 7. Example 3.3 — Testing Our Modular ElectroGeek Toolbox
print("Quadratic (1, -5, 6):", solve_quadratic(1, -5, 6))
print("Quadratic (1, 2, 5): ", solve_quadratic(1, 2, 5))
print("Min coins for $168:  ", min_coins(168))
print("Euler e (8 decimals):", estimate_e(8))
print("WiseDuck cookies:    ", max_meetings([1, 2, 4, 6, 5], [3, 5, 6, 7, 9]))
print("BabyDuck 6 cookies:  ", dice_ways(6, faces=2))   # 1 or 2 cookies!
print("Dice sum 6 (6-sided):", dice_ways(6, faces=6))
print("Max subarray sum:    ", max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]))

# %%
# 8. Built-in Modules & Libraries: import math
from math import pi, gcd as math_gcd

print("sqrt(25) =", math.sqrt(25))
print("factorial(5) =", math.factorial(5))
print("ceil(4.2) =", math.ceil(4.2), "| floor(4.9) =", math.floor(4.9))
print("sin(pi/2) =", math.sin(pi / 2), "| math.gcd(48, 18) =", math_gcd(48, 18))


# %%
# 9. Example 3.4 — Recursive Functions (Fibonacci, Cookies & Dice)
# Note: Without memoization/DP, two+ recursive calls create O(2^n) tree growth!
def fib_rec(n):
    if n <= 1:                              # Base case
        return n
    return fib_rec(n - 1) + fib_rec(n - 2)  # Branching recursive step

def cookies_rec(n):
    if n <= 1:
        return 1
    return cookies_rec(n - 1) + cookies_rec(n - 2)

def dice_rec(n, faces=6):
    if n == 0:
        return 1
    if n < 0:
        return 0
    return sum(dice_rec(n - f, faces) for f in range(1, faces + 1))

print("Recursive fib(6):     ", fib_rec(6))
print("Recursive cookies(6): ", cookies_rec(6))
print("Recursive dice(6):    ", dice_rec(6))


# %%
# 10. Example 3.5 — Euclidean Algorithm (GCD): Iterative vs Recursive
def gcd_iter(a, b):
    while b != 0:
        a, b = b, a % b
    return abs(a)

def gcd_rec(a, b):
    if b == 0:                              # Base case
        return abs(a)
    return gcd_rec(b, a % b)                # Single call -> O(log(min(a,b)))!

print("GCD iterative (48, 18):", gcd_iter(48, 18))
print("GCD recursive (48, 18):", gcd_rec(48, 18))

# %%
# 11. Example 3.6 — Prime Check (Simple vs 6k ± 1 Optimized)
def is_prime_simple(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True

def is_prime_6k(n):
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5                                   # Checks 6k-1 and 6k+1
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

for test_n in (1, 2, 3, 17, 25, 97):
    print(f"n={test_n:2d} -> simple: {is_prime_simple(test_n)} | 6k±1: {is_prime_6k(test_n)}")


# %%
# 12. Example 3.7 — Finding All Divisors of a Number (O(sqrt(n)) Pairing)
def get_divisors(n):
    divs = []
    i = 1
    while i * i <= n:
        if n % i == 0:
            divs.append(i)
            if i != n // i:                 # Avoid duplicate for perfect squares
                divs.append(n // i)
        i += 1
    return sorted(divs)

print("Divisors of 36:", get_divisors(36))
print("Divisors of 28:", get_divisors(28))