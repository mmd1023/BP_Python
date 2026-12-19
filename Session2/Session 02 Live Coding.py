"""
Python Geek — Session 02 (Live Coding: Conditionals, Loops & Lists)
Elmos University | Semester 4051 | TA: mmd (@ElectroGeek255)
"""
import math

# %%
# 1. Quick Recap: Conditionals (Smart Cafe + Age/Even-Odd)
n = int(input("Number (even/odd): "))
print("Even" if n % 2 == 0 else "Odd")

cups = int(input("Coffee cups: "))
if cups <= 0:
    print("Invalid count!")
else:
    total = cups * 3 * (0.8 if cups >= 3 else 1.0)
    print(f"Receipt: ${total:.2f}")


# %%
# 2. Loops: for, range(), while, break & continue
# range(start, stop, step) -> stop is excluded
for i in range(1, 6):
    print(i, end=" ")
print()

for i in range(10, 0, -2):                  # Countdown by 2
    print(i, end=" ")
print()

# while loop with break & continue
k = 0
while k < 6:
    k += 1
    if k == 3:
        continue                            # Skip 3
    if k == 5:
        break                               # Stop loop at 5
    print("k =", k)


# %%
# 3. Lists: Indexing, Slicing, Methods & 1-Line Input
nums = [10, 20, 30, 40, 50]
print(nums[0], nums[-1], nums[1:4])         # First, last, slice

# Essential list methods
nums.append(60)                             # Add to end
nums.insert(1, 15)                          # Insert at index 1
nums.remove(30)                             # Remove by value
last = nums.pop()                           # Remove & return last
nums.sort()                                 # Sort ascending
nums.reverse()                              # Reverse in place
print("List:", nums, "| popped:", last)

# Built-in functions on lists
print("len:", len(nums), "sum:", sum(nums), "min/max:", min(nums), max(nums))
print("20 in nums?", 20 in nums)

# Reading a list of integers in ONE line
user_nums = list(map(int, input("Enter numbers (space-separated): ").split()))
print("Your list:", user_nums, "| Sum:", sum(user_nums))


# %%
# 4. Example 2.1 — Quadratic Equation Solver (Real & Complex Roots)
# ax^2 + bx + c = 0  |  delta = b^2 - 4ac
a, b, c = map(float, input("Enter a b c: ").split())
delta = b**2 - 4 * a * c

if delta > 0:
    r1 = (-b + math.sqrt(delta)) / (2 * a)
    r2 = (-b - math.sqrt(delta)) / (2 * a)
    print(f"Two real roots: x1 = {r1:.3f}, x2 = {r2:.3f}")
elif delta == 0:
    r = -b / (2 * a)
    print(f"One double root: x = {r:.3f}")
else:
    real = -b / (2 * a)
    imag = math.sqrt(-delta) / (2 * a)
    print(f"Complex roots: {real:.3f} + {imag:.3f}i , {real:.3f} - {imag:.3f}i")


# %%
# 5. Example 2.2 — Coordinate Snail (Quera 597)
# 1:(0,0) -> 2:(1,0) -> 3:(1,1) -> 4:(-1,1) -> 5:(-1,-1) -> ... -> 14:(4,-3)
n = int(input("Snail step n: "))
x, y = 0, 0
for step in range(2, n + 1):
    rem = step % 4
    if rem == 2:
        x = -x + 1
    elif rem == 3:
        y = -y + 1
    elif rem == 0:
        x = -x
    else:
        y = -y
print(f"Step {n} -> ({x}, {y})")


# %%
# 6. Example 2.3 — Root Finding: Bisection Method
# Solve f(x) = e^x - cos(x) - 1 = 0 on [0, 1]
lo, hi = 0.0, 1.0
tol = 1e-6

while (hi - lo) / 2 > tol:
    mid = (lo + hi) / 2
    f_lo = math.exp(lo) - math.cos(lo) - 1
    f_mid = math.exp(mid) - math.cos(mid) - 1
    if f_mid == 0:
        break
    elif f_lo * f_mid < 0:
        hi = mid
    else:
        lo = mid

root = (lo + hi) / 2
print(f"Bisection root ≈ {root:.8f}")


# %%
# 7. Example 2.4 — Greedy Coin Change
# Coins: 100, 50, 10, 5, 2, 1 dollars -> minimum coins for n dollars
amount = int(input("Amount ($): "))
coins = [100, 50, 10, 5, 2, 1]
total_coins = 0

for coin in coins:
    cnt = amount // coin
    if cnt > 0:
        print(f"  ${coin} x {cnt}")
        total_coins += cnt
        amount %= coin
print("Minimum coins:", total_coins)


# %%
# 8. Example 2.5 — Euler's Number e (BabyDuck's Taylor Series)
# e = 1 + 1/1! + 1/2! + 1/3! + ... (no math.exp or math.factorial!)
decimals = int(input("Decimal places for e: "))
threshold = 0.5 * (10 ** (-decimals))

e_approx = 1.0
term = 1.0
k = 1
while term >= threshold:
    term /= k                               # term_k = term_{k-1} / k
    e_approx += term
    k += 1

print(f"e ≈ {e_approx:.{decimals}f} (computed in {k} terms)")


# %%
# 9. Example 2.6 — WiseDuck's Cookie Diplomacy (Greedy Interval Scheduling)
# Maximize non-overlapping meetings -> sort by earliest finish time!
starts = [1, 2, 4, 6, 5]
ends = [3, 5, 6, 7, 9]

meetings = sorted(zip(ends, starts))        # Sort by end time
cookies = 0
last_end = -1

for end_t, start_t in meetings:
    if start_t >= last_end:
        cookies += 1
        last_end = end_t
        print(f"  Attended [{start_t}, {end_t}]")
print("Max cookies for WiseDuck:", cookies)


# %%
# 10. Example 2.7 — Fibonacci, BabyDuck's Cookies & Dice Sum Ways
# 10A. Fibonacci list up to n
n = 10
fib = [0, 1]
for i in range(2, n + 1):
    fib.append(fib[i - 1] + fib[i - 2])
print(f"Fib(0..{n}):", fib, "| F(n) =", fib[n])

# 10B. BabyDuck has n cookies (eat 1 or 2 each time) -> how many ways?
n_cookies = 6
ways = [0] * (n_cookies + 1)
ways[0], ways[1] = 1, 1
for i in range(2, n_cookies + 1):
    ways[i] = ways[i - 1] + ways[i - 2]
print(f"Ways to eat {n_cookies} cookies:", ways[n_cookies])

# 10C. Dice Sum: ways to reach sum n using a 6-sided die (1..6)
target = 6
dice_ways = [0] * (target + 1)
dice_ways[0] = 1
for s in range(1, target + 1):
    for face in range(1, 7):
        if s - face >= 0:
            dice_ways[s] += dice_ways[s - face]
print(f"Ways to roll sum {target}:", dice_ways[target])


# %%
# 11. Example 2.8 — Maximum Subarray Sum (Prefix Sums)
# Subarray sum(i..j) = prefix[j+1] - prefix[i]
arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

# Build prefix sums: prefix[0] = 0
prefix = [0]
for val in arr:
    prefix.append(prefix[-1] + val)

best_sum = arr[0]
best_l, best_r = 0, 0
for i in range(len(arr)):
    for j in range(i, len(arr)):
        cur = prefix[j + 1] - prefix[i]
        if cur > best_sum:
            best_sum = cur
            best_l, best_r = i, j

print("Prefix sums:", prefix)
print(f"Max subarray: {arr[best_l:best_r + 1]} -> sum = {best_sum}")
# Self-study challenge: Look up Kadane's Algorithm for O(n) time!

# %%
# 12. Example 2.9 — Printing a Symmetric Star Diamond (*)
n = int(input("Diamond height (odd integer, e.g. 5): "))
if n % 2 == 0:
    n += 1                                  # Ensure odd height for symmetry
half = n // 2

for i in range(half + 1):                   # Upper half (growing)
    print(" " * (half - i) + "*" * (2 * i + 1))
for i in range(half - 1, -1, -1):           # Lower half (shrinking)
    print(" " * (half - i) + "*" * (2 * i + 1))