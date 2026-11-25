import math

"""

# convention : variable are should be in snake_case 


# 1.varibales - vairables are labels attached to a value in memory by using =

user_name = "Alice"
item_counter = 10
x,y = 10,20

# 2.Data types : int , float , str , bool , None ( every piece of data in python belongs to specific type )

age = 10
weight = 12.5
role = "AI Researcher"
is_admin = True


# 3.type conversion : can e inspect variable type or convert it into another type
# note: convert str into int raise ValueError

price_text = "150"
print(type(price_text))

price_num = int(price_text)
print(type(price_num))


# 4.operators : Arthmetic, Comparison, Logical

# Arthmetic 

num1 = 50
num2 = 30

total = num1+num2
diff = num1-num2
product =num1*num2
div = num1/num2  # always returns float
div1 = num1//num2 # drop decimals ( floor division )
remainder = num1%num2
exponent = num1**num2


# Comaprisons 

is_equal = num1 == num2
is_not_equal = num1 != num2
is_greater_than = num1 > num2
is_greater_than_or_equal_to = num1 >= num2
is_less_than = num1 < num2
is_less_than_or_equal_to = num1 <= num2


# Logical

# Simple True/False conditions
is_sunny = True
is_raining = False
have_umbrella = True

# 1. AND: Both conditions must be True
if is_sunny and not is_raining:
    print("Great weather! Go for a walk without an umbrella.")

# 2. OR: At least one condition must be True
if is_sunny or have_umbrella:
    print("You are good to go outside!")

# 3. NOT: Flips True to False (and False to True)
if not is_raining:
    print("Leave the raincoat at home.")

# 4. Combining them together
if is_raining and not have_umbrella:
    print("Stay inside, you will get wet!")
else:
    print("Ready to step out!")




# 5. Input/Output and Formatted Strings (f-strings)
target_role = input("Define your ultimate AI milestone: ") # AI Researcher
timeline_days = input("Commit to a timeline (in days): ") # 30 days

print(
    f"Mission locked: I am transforming into a {target_role} within the next"
    f" {timeline_days} days."
)


# 6. Conditional Statements if,elif,else

# Outer and Inner if-elif-else example: Ordering food on a delivery app
order_status = "Delivered"
rating = 5

if order_status == "Delivered":
    print("Order delivered!")
    
    # Inner if-elif-else (runs only when order is Delivered)
    if rating == 5:
        print("Thank you for the 5-star rating!")
    elif rating >= 3:
        print("Thanks for your feedback!")
    else:
        print("Sorry for the experience. Support will contact you.")

elif order_status == "On the way":
    print("Your food is arriving soon!")

else:
    print("Your order is still being prepared.")


"""


import math

# ==========================================
# PART A: CORE PYTHON FUNDAMENTALS & QUIRKS
# ==========================================
print("--- PART A ---")

# A1. Floating-Point Precision
print(0.1 + 0.2 == 0.3)
print(f"actual value of 0.1 is : {0.1:0.20f}")
"""
Why this is False:
print(0.1 + 0.2 == 0.3)  # False (0.1 + 0.2 evaluates to 0.30000000000000004)

LESSON LEARNED:
1. Computers store floats using binary floating-point arithmetic (base-2 scientific notation: 1.xxx * 2^n).
2. Fractions like 1/10 (1 / (2*5)) do not divide cleanly into base-2, creating an infinite repeating binary pattern.
3. Because memory is finite (64 bits), Python rounds this infinite pattern into the closest binary approximation (e.g., 0.1 becomes 0.10000000000000000555).

HOW TO FIX IT:
Option 1: General math (check if numbers are close within a tiny tolerance)
print(math.isclose(0.1 + 0.2, 0.3))  # True
"""

# A2. Negative Floor Division & Modulus
print(-7 // 2, -7 % 2)    # Output: -4  1
print(-7 // -2, -7 % -2)  # Output:  3 -1
"""
LESSON LEARNED:
1. Floor Division (//): Always rounds down to the next smallest integer 
   on the number line (e.g., -3.5 rounds down to -4).
2. Modulus (%): The remainder always keeps the sign of the divisor 
   (the second number), satisfying: (a // b) * b + (a % b) == a.
"""

# A3. Negative Exponents
print(2 ** -1, type(2 ** -1))
"""
LESSON LEARNED:
In Python, raising an integer to a non-negative integer power returns an int, whereas a negative power returns a float.
"""

# A4. Booleans as Integers
print(True + True)
print(False * 100)
"""
LESSON LEARNED: bool is a subclass of int (True == 1, False == 0), so math operators treat True + True as 1 + 1 = 2.
"""

# A5. Truthy vs. Falsy Values
print(bool("False"), bool(""), bool(0.0), bool([]), bool(None))
"""
LESSON LEARNED: bool() doesn't parse text—it treats empty or zero values ("", 0, [], None) as False, and any non-empty/non-zero value (even "False" or " ") as True. [By default, everything is True]
"""

# A6. Identity (`is`) vs. Equality (`==`) and `None`
print(None == False, None is None)
"""
LESSON LEARNED:
1. '==' vs 'is':
   - '==' checks VALUE equality (do they have the same value?).
   - 'is' checks IDENTITY (do they point to the exact same memory address?).
2. None is a Singleton:
   - Python creates only ONE None object in memory; every None points to it.
   - Always check for None using 'is' (e.g., `if x is None:`), not '=='.
3. Falsy vs. Equal to False:
   - None is "falsy" (bool(None) -> False), meaning it acts like False in an `if` check.
   - However, being "falsy" does NOT make it equal (==) to False or 0.
"""

# A7. NaN (Not a Number)
print(float("nan") == float("nan"))
print("nan" != "nan")
"""
LESSON LEARNED: nan ("Not a Number") is a special float for undefined math results that is never equal to anything (even itself), so always check for it using math.isnan(x) instead of ==. Plain "nan" in quotes is just a normal string.
"""

# A8. Truncation (`int`) vs. Banker's Rounding (`round`)
print(int(-3.9), round(2.5), round(3.5))
"""
LESSON LEARNED: int() truncates toward zero (-3.9 -> -3), while round() uses Banker's Rounding (Round Half to Even), so exact .5 ties round to the nearest even integer (2.5 -> 2, 3.5 -> 4). Use Decimal library for "Always round half up".
"""

# A9. Chained Comparisons
print(1 < 2 < 3, 3 > 2 > 2)
"""
LESSON LEARNED: Python chains comparisons using a hidden `and` (a < b < c becomes (a < b) and (b < c)), so 1 < 2 < 3 is True and True (True), while 3 > 2 > 2 is True and False (False).
"""

# A10. Short-Circuit Evaluation (`and` / `or`)
print(0 or "default", 5 and 0, None or None)
"""
LESSON LEARNED: Python's `and` and `or` do not return booleans—they short-circuit and return the actual operand value that decided the result (0 or "default" -> "default", 5 and 0 -> 0).
"""

# A11. Arbitrary-Precision `int` vs. Fixed-Precision `float`
print(10 ** 20 + 1, 1e20 + 1 == 1e20)
"""
LESSON LEARNED: 1e20 is scientific notation (1 x 10^20) that creates a fixed-size 64-bit float (only ~15-17 digits of precision, so + 1 gets lost), whereas 10 ** 20 creates an arbitrary-precision int that grows in memory to keep every digit exact.
"""

# A12. Variables as References & Integer Immutability
a = b = 10
b += 1
print(a, b)
"""
LESSON LEARNED: Variables are labels (references) pointing to objects in memory, not boxes holding values. Because integers are IMMUTABLE, `b += 1` cannot change `10` in place—it creates a new `11` object and moves `b` to it, leaving `a` pointing to `10`.
"""

# A13. True Division (`/`) vs. Floor Division (`//`)
print(type(5 / 1), type(5 // 1), type(5.0 // 1))
"""
LESSON LEARNED: `/` always returns a float, whereas floor division `//` returns an int only when both operands are integers—if either operand is a float (5.0 // 1), the result is a float (5.0).
"""

# A14. F-String Format Specifiers
print(f"{1234.5678:.2f} {0.000123:.2e} {42:08b} {0.256:.1%}")
"""
LESSON LEARNED: Inside f-strings, `{value:format}` styles the value after `:`:
`:.2f` rounds float to 2 decimals (`1234.57`), `:.2e` uses scientific notation with 2-digit padded exponent (`1.23e-04`),
`:08b` converts to binary padded with `0`s to 8 bits (`00101010`), and `:.1%` multiplies by 100 with 1 decimal and `%` (`25.6%`).
"""

# A15. String Concatenation & Repetition
print("5" + "5", "5" * 3)
"""
LESSON LEARNED: With strings, `+` performs concatenation (`"5" + "5"` -> `"55"`), while `*` performs repetition (`"5" * 3` -> `"555"`).
"""


# ==========================================
# PART B: APPLIED EXERCISES (B1 - B15)
# ==========================================
print("--- PART B ---")

# B1. Swap two variables without a temp variable
a, b = 3, 7
a, b = b, a
assert (a, b) == (7, 3)
"""
LESSON LEARNED: A tuple is only formed temporarily on the right (`(3, 7)`) and immediately unpacked into separate variables on the left, so `a` and `b` end up as individual `int`s (whereas `x = 3, 7` with one variable stays a `tuple`).
"""

# B2. Safe float comparison
x = 0.1 + 0.2
close = math.isclose(x, 0.3)
assert close is True and (x == 0.3) is False

# B3. Seconds to Hours, Minutes, Seconds
total_seconds = 98765
h = total_seconds // 3600
rem = total_seconds % 3600
m = rem // 60
s = rem % 60
assert (h, m, s) == (27, 26, 5)
"""
LESSON LEARNED: `divmod(a, b)` returns `(a // b, a % b)` as a tuple in one operation, making it ideal for unpacking quotients and remainders like hours, minutes, and seconds.
"""

# B4. Training loop maths (integer ceiling division)
dataset_size, batch_size = 50_000, 128
full_batches = dataset_size // batch_size
last_batch = dataset_size % batch_size
steps_per_epoch = full_batches + 1 if last_batch > 0 else full_batches
assert (full_batches, last_batch, steps_per_epoch) == (390, 80, 391)
"""
LESSON LEARNED: `(a + b - 1) // b` computes ceiling division using only integers—adding `b - 1` bumps any non-zero remainder up to the next multiple, while leaving exact multiples unchanged.
"""

# B5. String-to-number parsing
lr_text = "0.001"
epochs_text = "30.0"
lr = float(lr_text)
epochs = int(float(epochs_text))
assert lr == 0.001 and epochs == 30 and type(epochs) is int
"""
LESSON LEARNED: `int("30.0")` raises a `ValueError` because of the decimal point; convert to `float` first (`int(float("30.0"))`).
"""

# B6. Model size (Linear layer 784 -> 512, float32 = 4 bytes/param)
input_feat, output_feat = 784, 512
bias = 512
params = (input_feat * output_feat) + bias
size_mb = (params * 4) / (1024 ** 2)
assert params == 401_920
assert math.isclose(size_mb, 1.5332, rel_tol=1e-3)

# B7. Branching logic (ReLU, Leaky ReLU, Sign)
for x, exp_relu, exp_leaky, exp_sign in [(-2.0, 0.0, -0.02, -1), (0.0, 0.0, 0.0, 0), (3.0, 3.0, 3.0, 1)]:
    relu = None
    leaky_relu = None
    sign = None
    if x > 0:
        relu = x
        leaky_relu = x
        sign = 1
    elif x == 0:
        relu = 0.0
        leaky_relu = 0.0
        sign = 0
    else:
        relu = 0.0
        leaky_relu = 0.01 * x
        sign = -1
    assert math.isclose(relu, exp_relu) and math.isclose(leaky_relu, exp_leaky) and sign == exp_sign

# B8. Learning-rate schedule (chained if/elif/else ranges)
base_lr = 0.1
for epoch, expected in [(0, 0.02), (4, 0.1), (10, 0.1), (40, 0.01), (70, 0.001)]:
    lr = None
    if epoch < 5:
        lr = base_lr * (epoch + 1) / 5
    elif epoch < 30:
        lr = base_lr
    elif epoch < 60:
        lr = base_lr * 0.1
    else:
        lr = base_lr * 0.01
    assert math.isclose(lr, expected), (epoch, lr, expected)

# B9. Early stopping (state updates + ternary conditional)
patience, min_delta = 3, 1e-3
for val_loss, best_loss, counter, exp_decision, exp_counter in [
    (0.50, 0.60, 2, "continue", 0),
    (0.5995, 0.60, 1, "continue", 2),
    (0.61, 0.60, 2, "stop", 3),
]:
    decision = None
    if val_loss < best_loss - min_delta:
        best_loss = val_loss
        counter = 0
    else:
        counter += 1
    decision = "stop" if counter >= patience else "continue"
    assert (decision, counter) == (exp_decision, exp_counter)

# B10. The `or` default trap (`0.0` is falsy, check `is None` explicitly)
for user_lr, expected in [(None, 1e-3), (0.0, 0.0), (5e-4, 5e-4)]:
    lr = 1e-3 if user_lr is None else user_lr
    assert lr == expected

# B11. Classification metrics with zero-division guards
for tp, fp, fn, tn, exp_p, exp_r, exp_f1 in [
    (40, 10, 20, 30, 0.8, 0.6667, 0.7273),
    (0, 0, 0, 50, 0.0, 0.0, 0.0),
]:
    precision = 0.0 if tp + fp == 0 else tp / (tp + fp)
    recall = 0.0 if tp + fn == 0 else tp / (tp + fn)
    f1 = 0.0 if precision + recall == 0 else 2 * precision * recall / (precision + recall)
    assert math.isclose(precision, exp_p, abs_tol=1e-3)
    assert math.isclose(recall, exp_r, abs_tol=1e-3)
    assert math.isclose(f1, exp_f1, abs_tol=1e-3)

# B12. Floating-point accumulation vs. `math.fsum`
total = 0.0
for _ in range(10):
    total += 0.1
exact = math.fsum([0.1] * 10)
assert total != 1.0 and exact == 1.0

# B13. Numerically stable softmax for logits (1000, 1001, 1002).
z1, z2, z3 = 1000.0, 1001.0, 1002.0
maxi = max(z1, z2, z3)
e1 = math.exp(z1 - maxi)
e2 = math.exp(z2 - maxi)
e3 = math.exp(z3 - maxi)
s = e1 + e2 + e3
p1, p2, p3 = e1 / s, e2 / s, e3 / s
assert math.isclose(p1 + p2 + p3, 1.0)
assert math.isclose(p1, 0.0900, abs_tol=1e-3) and math.isclose(p3, 0.6652, abs_tol=1e-3)

# B14. Input parsing mini-project.
raw = "30 days"
timeline_days = int(raw.split()[0])
target_role = "AI Researcher"
msg = f"Mission locked: {target_role} in {timeline_days} days ({timeline_days / 7:.1f} weeks)"
assert timeline_days == 30
assert msg == "Mission locked: AI Researcher in 30 days (4.3 weeks)"

# B15. Report formatting with f-strings.
loss, acc, lr = 0.0123456, 0.985, 0.001
row = f"loss=  {loss:.4f} | acc= {acc:.2%} | lr={lr:.2e}"
assert row == "loss=  0.0123 | acc= 98.50% | lr=1.00e-03"




