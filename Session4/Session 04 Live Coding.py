"""
Python Geek — Session 04 (Live Coding: Data Structures & Core Problem Solving)
Elmos University | Semester 4051 | TA: mmd (@ElectroGeek255)
"""
import math

# %%
# 1. Lists Recap: Indexing, Slicing, Methods & 1-Line Input
nums = [30, 10, 50, 20, 40]
nums.append(60)
nums.sort()                                 # Ascending: [10, 20, 30, 40, 50, 60]
nums.sort(reverse=True)                     # Descending
print("Sorted desc:", nums, "| Slice [1:4]:", nums[1:4])


# %%
# 2. Tuples: Immutable Ordered Sequences & Unpacking
point = (3, 4)
x, y = point                                # Tuple unpacking
dist = math.hypot(x, y)                     # sqrt(x^2 + y^2) = 5.0
colors = ("purple", "cyan", "purple", "green")
print(f"Point ({x}, {y}) -> dist={dist} | count('purple')={colors.count('purple')}")
# point[0] = 10  # TypeError: tuples are immutable!


# %%
# 3. Dictionaries: Key-Value Pairs & Essential Methods
scores = {"WiseDuck": 95, "Sparky": 88, "BabyDuck": 92}
scores["Wanderer"] = 90                     # Add new key-value pair
print("Sparky:", scores.get("Sparky", 0), "| Root:", scores.get("Root", 0))
for name, sc in scores.items():
    print(f"  {name}: {sc}")


# %%
# 4. Strings: Character Indexing, Slicing & Essential Methods
msg = "  Python Geek 4051!  "
clean = msg.strip().lower()                 # Remove edges & lowercase
words = clean.split()                       # Split into list of words
joined = "-".join(words)                    # Join with '-'
print("Clean:", clean, "| Joined:", joined)
print("Replace:", clean.replace("geek", "pro"), "| '4051'.isdigit():", "4051".isdigit())


# %%
# 5. Example 4.1 — Ballot Box Election Counter (Single-Pass Dictionary)
ballots = [
    "WiseDuck", "Sparky", "BabyDuck", "WiseDuck",
    "BabyDuck", "WiseDuck", "Sparky", "WiseDuck", "Wanderer"
]
votes = {}
winner = ""
max_votes = 0

for candidate in ballots:
    votes[candidate] = votes.get(candidate, 0) + 1
    if votes[candidate] > max_votes:
        max_votes = votes[candidate]
        winner = candidate

print("Vote tally:", votes)
print(f"Winner: {winner} with {max_votes} votes!")


# %%
# 6. Example 4.2 — Digits Toolkit (Count, Sum & Reverse — Math vs String)
n = 48291

# A) Pure integer math (% 10 and // 10) — works without strings!
temp = abs(n)
digit_count = 1 if temp == 0 else 0
digit_sum = 0
reversed_num = 0

while temp > 0:
    d = temp % 10                           # Extract last digit
    digit_sum += d
    reversed_num = reversed_num * 10 + d    # Shift left & append digit
    digit_count += 1
    temp //= 10                             # Drop last digit

# B) Counting digits using log10 (for n > 0)
log_digits = 1 if n == 0 else int(math.log10(abs(n))) + 1

# C) String approach (for comparison)
str_sum = sum(int(ch) for ch in str(abs(n)))

print(f"n = {n} -> digits(loop)={digit_count}, digits(log10)={log_digits}")
print(f"digit_sum(math)={digit_sum}, digit_sum(str)={str_sum}, reversed={reversed_num}")


# %%
# 7. Example 4.3 — Giant Seconds Converter (Days, Hours, Minutes, Seconds)
total_sec = 100000
days = total_sec // 86400
rem = total_sec % 86400
hours = rem // 3600
rem %= 3600
minutes = rem // 60
seconds = rem % 60
print(f"{total_sec}s = {days}d {hours}h {minutes}m {seconds}s")


# %%
# 8. Example 4.4 — Number Theory Trio: Divisors, Prime & Perfect Numbers
def get_divisors(n):
    divs = []
    i = 1
    while i * i <= n:
        if n % i == 0:
            divs.append(i)
            if i != n // i:
                divs.append(n // i)
        i += 1
    return sorted(divs)


def is_prime(n):
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def is_perfect(n):
    """True if sum of proper divisors (excluding n) equals n (e.g. 6, 28, 496)."""
    if n < 2:
        return False
    return sum(get_divisors(n)) - n == n


print("Divisors of 28:", get_divisors(28))
print("Primes up to 20:", [x for x in range(2, 21) if is_prime(x)])
print("Perfect numbers up to 500:", [x for x in range(1, 501) if is_perfect(x)])


# %%
# 9. Example 4.5 — Multiplication Table (Nested Loops)
size = 6
for i in range(1, size + 1):
    for j in range(1, size + 1):
        print(f"{i * j:4d}", end="")
    print()


# %%
# 10. Example 4.6 — Conditionals & Loops Classics
# 10A. Conditionals: Sparky's Tiered Electricity Bill
# First 100 kWh: $2/kWh | Next 100 kWh: $4/kWh | Above 200 kWh: $7/kWh
kwh = 240
if kwh <= 100:
    bill = kwh * 2
elif kwh <= 200:
    bill = 100 * 2 + (kwh - 100) * 4
else:
    bill = 100 * 2 + 100 * 4 + (kwh - 200) * 7
print(f"Electricity bill for {kwh} kWh = ${bill}")

# 10B. Loops: Collatz Rocket Trajectory (3n + 1)
val = 27
steps = 0
peak = val
while val != 1:
    val = val // 2 if val % 2 == 0 else 3 * val + 1
    steps += 1
    if val > peak:
        peak = val
print(f"Collatz(27): reached 1 in {steps} steps | peak altitude = {peak}")


# %%
# 11. Example 4.7 — Clean Non-Recursive Functions (Palindrome & Armstrong)
def reverse_number(n):
    rev = 0
    while n > 0:
        rev = rev * 10 + n % 10
        n //= 10
    return rev


def is_palindrome(n):
    return n >= 0 and n == reverse_number(n)


def is_armstrong(n):
    """e.g., 153 = 1^3 + 5^3 + 3^3."""
    if n < 0:
        return False
    k = 1 if n == 0 else int(math.log10(n)) + 1
    total, temp = 0, n
    while temp > 0:
        total += (temp % 10) ** k
        temp //= 10
    return total == n


print("Palindromes:", [x for x in (121, 123, 1331, 404) if is_palindrome(x)])
print("Armstrong numbers (1..1000):", [x for x in range(1, 1001) if is_armstrong(x)])


# %%
# 12. Example 4.8 — Medium Greedy: BabyDuck's River Crossing (Rescue Boats)
# Each boat carries at most 2 ducks and max total weight `limit`.
def min_rescue_boats(weights, limit):
    w = sorted(weights)
    left, right = 0, len(w) - 1
    boats = 0
    while left <= right:
        if left < right and w[left] + w[right] <= limit:
            left += 1                       # Pair lightest with heaviest
        right -= 1                          # Heaviest always boards
        boats += 1
    return boats


ducks = [30, 50, 70, 80, 20]
print(f"Weights {ducks}, limit=100 -> min boats = {min_rescue_boats(ducks, 100)}")