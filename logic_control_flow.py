
# Logic and Control Flow

"""


# for loop - picks item from group one by one 
items = [1,2,3]

for item in items:
    print(item)     # when index not needed

for idx,val in enumerate(items):
    print(f"{idx}-{val}")


# while loops - keep rotating actions as long as a rule stays true

water = 100
while water > 10:
    water = water / 2  # keep pouring out half until 10 or less is left
print(water)



# break,continue,pass - traffic signs inside loop

fruits = ["apple", "rotten", "banana", "poison", "mango"]
for fruit in fruits:
    if fruit == "rotten":
        continue        # skip the rotten one, keep checking the rest
    if fruit == "poison":
        break           # danger! stop checking immediately
    print("Eat:", fruit)


#range - quick way to count numbers from start to stop

for step in range(1, 6):  # counts 1, 2, 3, 4, 5
    print("Step", step)


# nested loop - loop insde another loop

shirts = ["red", "blue"]
pants = ["jeans", "shorts"]
for shirt in shirts:
    for pant in pants:
        print(shirt, "with", pant)



# enumerate() gives both position and number

winners = ["Ann", "Bob", "Cy"]
for place, name in enumerate(winners):
    print(place, name)  # prints: 0 Ann, 1 Bob, 2 Cy



# Zips two lists together side-by-side like a jacket zipper, matching the 1st item with the 1st, the 2nd with the 2nd, and so on.

names = ["Ann", "Bob"]
scores = [99,90]
for name, score in zip(names, scores):
    print(name, "got", score)


# comprehension A neat one-line shortcut to build a brand-new list from an old list—transforming items and optionally filtering out the ones you don't want.

numbers = [1,2,3,8,10]
big_doubled = [n * 2 for n in numbers if n > 5]
# keeps numbers bigger than 5 (8 and 10), then doubles them -> [16, 20]


# comprehension in dict and sets The exact same one-line shortcut, except you use curly brackets {} to build a lookup table (key: value) or a collection with no duplicates.

words = ["hi", "hello", "hi"]
unique_lengths = {len(w) for w in words}        # {2, 5} (no duplicates)
word_lengths = {w: len(w) for w in words}        # {'hi': 2, 'hello': 5}


# ======================================================================
# for loops (Python iteration protocol)   [Phase 6 - Loops]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: Data reaches a researcher as streams of items. Loops over streams behave differently from loops over lists (single pass, lazy, order rules), and wrong assumptions give silently wrong results.
 
print("--- PART A: predict the output ---")
 
# A1
d = {"a": 1}
try:
    for k in d:
        d["b"] = 2 # dictionary should change size durin iteration
except RuntimeError as e:
    print(type(e).__name__)
# my guess: Missing Key Error
 
# A2
nums = [1, 2, 3, 4]
for n in nums:
    if n % 2 == 0:
        nums.remove(n)
print(nums)
# my guess: [1,3]
 
# A3
it = iter([1, 2, 3])
for x in it:
    break
print(list(it))
# my guess:[2,3]
 
# A4
it = iter([1, 2])
print(next(it), next(it), next(it, "end"))
# my guess: 1 2 end
 
# A5
funcs = []
for i in range(3):
    funcs.append(lambda: i)
fixed = []
for i in range(3):
    fixed.append(lambda i=i: i)
print([f() for f in funcs], [g() for g in fixed])
# my guess: [2,2,2] [0,1,2]  
 
# A6
print(list(map(str, [1, 2])), list(filter(None, [0, 1, "", 2, None])))
# my guess: ['1','2']  [1,2]
 
# A7
try:
    for zzz in []:
        pass
    print(zzz)
except NameError:
    print("NameError")
# my guess: NaemEError
 
print("--- PART B: code it ---")
 
# B1. Sort the items by value DESCENDING, ties by key ASCENDING -> list of (key, value) tuples
data = {"b": 2, "a": 2, "c": 5}
ranked = None
ranked = (sorted(data.items(),key=lambda item: (-item[1],item[0])))
assert ranked == [("c", 5), ("a", 2), ("b", 2)]
 
# B2. Filter a list IN PLACE (the same list object must survive, other references see the change)
items = [5, 12, 7, 20, 3]
same_list = items
items[:] = [x for x in items if x<10]
assert items == [5, 7, 3] and items is same_list
 
# B3. Take exactly 3 items from an iterator, then sum whatever is LEFT in the same iterator
it = iter(range(10))
first_three = []
rest_total = None
for _ in range(3):
    first_three.append(next(it))
rest_total=0
rest_total =sum(it)
assert first_three == [0, 1, 2] and rest_total == 42
 
# B4. Two-argument iter(callable, sentinel): read items until the first "" (sentinel) shows up
lines = ["a", "b", "", "c"]
it = iter(lines)
collected = list(iter(lambda:next(it),""))
assert collected == ["a", "b"]
 
# B5. Build three callables returning 0, 10, 20 (fix the late-binding trap from A5)
fs = []
for i in [0,10,20]:
    fs.append(lambda i=i:i)
assert [f() for f in fs] == [0, 10, 20]
 
# B6. First number above 10 or None, using next() on a generator expression (no loop, no index)
for nums, expected in [([1, 5, 12, 30], 12), ([1, 2], None), ([], None)]:
    first_big = None
    it = iter(nums)
    first_big = next((x for x in nums if x>10),None)
    assert first_big == expected
 
# B7. Nested unpacking in the loop header: positions where the two halves of a pair are equal
pairs = [(1, 1), (2, 3), (4, 4)]
equal_positions = []
for idx,val in enumerate(pairs):
    if (val[0] - val[1] == 0):
        equal_positions.append(idx)
assert equal_positions == [0, 2]
 
# B8. Prove that adding keys while looping over a dict raises RuntimeError, then do it the safe way
d = {"a": 1, "b": 2}
raised = False
try:
    for i in d:
        d["c"]=3
except Exception as e:
    raised=True
    print(e)
assert raised
d = {"a": 1, "b": 2}
for i in ["ax","bx"]:
    d[i]=0
assert d == {"a": 1, "b": 2, "ax": 0, "bx": 0}
 
# B9. Sum the tokens that are valid ints, collect the bad ones (try/except INSIDE the loop)
tokens = ["1", "2", "x", "4.5", "7"]
total = 0
bad = []
for i in tokens:
    try:
        temp=int(i)
        total+=temp
    except ValueError:
        bad.append(i)
assert total == 10 and bad == ["x", "4.5"]
 
# B10. Reproducible output. The order of a set of strings can change between runs (hash randomisation), so never
#      rely on it. Make a stable alphabetical list from the set, and a stable first-seen-order list.
words = ["pear", "apple", "pear", "fig", "apple"]
stable_sorted = first_seen = None
seen = {}
idx=0
seen_set = set()
for word in words:
    if word not in seen_set:
        seen_set.add(word)
        seen[idx]=word
        idx+=1
first_seen = sorted(seen)
stable_sorted = sorted(seen_set)
assert stable_sorted == ["apple", "fig", "pear"] and first_seen == ["pear", "apple", "fig"]
 
print("--- PART C: explain in your own words ---")
# C1. What happens when you remove items from a list while looping over it, and when you add keys to a dict while
#     looping over it? Which is more dangerous and why (see A1, A2)?
# my answer: while looping iteration idx goes forward lsit shoifts backwards idx goes frontwards also in dict while ey chane in looping hahs changes misising vlaue ahshes
# C2. What is an iterator vs an iterable? Why can you loop over a list twice but not over iter(list) twice?
# my answer: iterator get all element for strema from iterbale which are able to iterate is iterable , while iterator is one stremaline eahc content form iterble
# C3. Explain the late-binding closure in A5 and give two fixes.
# my answer: set default i=i at the time of creation itself other
# C4. Why must you never rely on the order of a set of strings, and what do you use instead (B10)?
# my answer: no workaround except b10
print("ALL CHECKS PASSED")



# ======================================================================
# while loops, numeric semantics, retries   [Phase 6 - Loops]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: while loops run until a numeric condition holds (convergence, retries, search). Exact integer vs floating-point behaviour decides whether they stop correctly.
 
print("--- PART A: predict the output ---")
 
# A1
print(-7 // 2, -7 % 2, int(-7 / 2), divmod(-7, 2))
# my guess:-4  1  -3  (-4,1)  since // round off towards lower vlaue  remainder takes denominator sign
 
# A2
print(2 ** 100, (2 ** 100).bit_length(), 2 ** 63 - 1 + 1 > 2 ** 63 - 1)
# my guess: ??/ doubt
 
# A3
n = 0
while (n := n + 3) < 10:
    pass
print(n)
# my guess:12
 
# A4
x = 0.0
count = 0
while x != 1.0 and count < 20:
    x += 0.1
    count += 1
print(count, x == 1.0)
# my guess:20 Flase
 
# A5
i = 0
while i < 3:
    i += 1
else:
    print("else", i)
# my guess:"else",3
 
# A6
print(1_000_000 + 0b101 + 0o17 + 0xFF)
# my guess: no idea
 
print("--- PART B: code it ---")
 
# B1. Python has no do-while. Emulate "double n at least once, keep going until n >= 100"
for n, expected_n, expected_steps in [(1, 128, 7), (500, 1000, 1)]:
    steps = 0
    while True:
        n*=2
        steps+=1
        if n >= 100:
            break
    assert (n, steps) == (expected_n, expected_steps)
 
# B2. Cut a string into pieces of 3 using the walrus operator in the while condition
data = "abcdefghij"
pos = 0
chunks = []
while len(temp := data[:3]) != 0:
    chunks.append(temp)
    data = data[3:]
assert chunks == ["abc", "def", "ghi", "j"]
 
# B3. Retry loop. Each attempt either works or raises ConnectionError (simulated by `outcomes`).
#     Stop at the first success or after max_attempts. Count attempts and errors.
outcomes = ["fail", "fail", "ok", "ok"]
max_attempts = 5
attempts = 0
errors = 0
succeeded = False
for i in outcomes:
    attempts+=1
    if(i == "fail"):
        errors+=1
        pass
    else:
        succeeded = True
        break
assert (attempts, errors, succeeded) == (3, 2, True)


import math
# B4. Truncating division: round the quotient toward zero (Python's // floors). Return (quotient, remainder)
#     where the remainder has the sign of the dividend (this is what math.fmod computes).
for a, b, expected in [(-7, 2, (-3, -1)), (7, -2, (-3, 1)), (7, 2, (3, 1)), (-7, -2, (3, -1))]:
    q = r = None
    q=int(a/b)
    r = a-(q*b)
    assert (q, r) == expected and math.fmod(a, b) == r
 
# B5. Python ints never overflow. Simulate a fixed-width 32-bit signed integer (as used by array types and
#     hashing) by wrapping a value into
#     [-2**31, 2**31 - 1] with one arithmetic expression
for x, expected in [(2 ** 31, -2 ** 31), (2 ** 31 - 1, 2 ** 31 - 1), (-2 ** 31 - 1, 2 ** 31 - 1), (2 ** 32 + 5, 5)]:
    wrapped = ((x + 2**31) % 2**32) - 2**31
    assert wrapped == expected
 
# B6. Add 0.1 until the total is close to 1.0 using math.isclose (never compare floats with !=)
x = 0.0
steps = 0
while True:
    x+=0.1
    steps+=1
    if(math.isclose(x,1.0)):
        break
assert steps == 10 and x != 1.0
 
# B7. Fast power with modulus by repeated squaring (while e > 0, use e & 1 and e >>= 1)
for base, exp, mod in [(2, 10, 1000), (3, 200, 13), (7, 0, 5), (12345, 6789, 10007)]:
    result = 1
    b=base%mod
    e=exp
    while e>0:
        if(e&1 == 1):
            result = (result*b) % mod
        b = (b*b) % mod
        e //= 2
    assert result == pow(base, exp, mod)
 
# B8. The iterator protocol by hand: a while-True loop that stops on StopIteration
it = iter([1, 2, 3])
seen = []
while True:
    try:
       seen.append(next(it))
    except StopIteration as SI:
       print("While Lopp Stopped")
       break
assert seen == [1, 2, 3]
 
# B9. Iterate Newton's method for sqrt(2) with a for/else: converged when |x*x - 2| < tol,
#     otherwise the else branch runs. `iterations` must hold the count used.
for tol, max_iter, expect_ok in [(1e-12, 50, True), (1e-30, 3, False)]:
    x = 1.0
    iterations = 0
    converged = False
    for _ in range(max_iter):
        iterations += 1
        x = 0.5 * (x + (2/x))
        if abs(x*x - 2) < tol:
            converged = True
            break
    else:
        converged = False
    assert converged == expect_ok
    if converged:
        assert iterations == 5 and math.isclose(x, 2 ** 0.5)
 
# B10. Fixed-point iteration: repeat x = cos(x) until two consecutive values differ by less than 1e-12.
#      Give up after 100 rounds (never loop without a limit).
x = 1.0
iterations = 0
for _ in range(100):
    iterations += 1
    next_x = math.cos(x)
    if abs(next_x-x) < 1e-12:
        x=next_x
        break
    x=next_x
assert math.isclose(x, 0.7390851332151607, rel_tol=1e-9) and iterations < 100
 
print("--- PART C: explain in your own words ---")
# C1. Why does Python floor for // and %, and where does the difference from truncation matter
#     (circular indexes, time arithmetic, results from other libraries)?
# my answer: // moves floors to smallest next num % give sign of denominator
# C2. Python ints are unbounded but floats are 64-bit IEEE. Which of the two silently loses precision, and
#     when does a Python program still "overflow"?
# my answer: no idea
# C3. What does while-else do, and why is a retry loop with for/else + break cleaner than a flag variable?
# my answer: while-else do might be stack overrflow if condition not hits so for retyr is best than while need flag vairbale
print("ALL CHECKS PASSED")


# ======================================================================
# break, continue, pass + try/except/else/finally in loops   [Phase 6 - Loops]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: Skipping bad records, stopping early and always cleaning up after errors is daily work on messy data. try/finally, for/else and match keep that code correct.
 
print("--- PART A: predict the output ---")
 
# A1
for i in range(3):
    try:
        if i == 1:
            continue
        print("body", i)
    finally:
        print("fin", i)
# my guess: body 0 fin 0
#                  fin 1
#           body 2 fin  2
 
# A2
for i in range(3):
    try:
        break
    finally:
        print("cleanup")
print(i)
# my guess: cleanup
#           0
 
# A3
print(... is Ellipsis, type(...).__name__)
# my guess: True Ellipsis
 
# A4
for i in range(2):
    for j in range(3):
        if j == 5:
            break
    else:
        print("no break", i)
# my guess: no break 0 no break 1
 
# A5
try:
    x = int("12")
except ValueError:
    print("bad")
else:
    print("ok", x)
finally:
    print("done")
# my guess: ok 12 done
 
# A6
for i in range(2):
    try:
        raise ValueError
    except ValueError:
        continue
    finally:
        print("f", i)
# my guess: f 0 f 1
 
print("--- PART B: code it ---")
 
# B1. Python has no labeled break. Find the first negative number in a grid as (row, col) and leave
#     BOTH loops using the for / else / continue / break idiom.
for grid, expected in [([[1, 2], [3, -4], [5, 6]], (1, 1)), ([[1, 2], [3, 4]], None)]:
    found = None
    for i,v1 in enumerate(grid):
        for j,v2 in enumerate(v1):
            if(v2 < 0):
                found = (i,j)
                break
        else:
            continue
        break
    assert found == expected
 
# B2. Same task, but leave both loops by raising and catching your own exception
class Found(Exception):
    pass
 
for grid, expected in [([[1, 2], [3, -4], [5, 6]], (1, 1)), ([[1, 2], [3, 4]], None)]:
    found = None
    try:
        for i,row in enumerate(grid):
            for j,col in enumerate(row):
                if(col < 0):
                    found = i,j
                    raise Found((i,j))
    except Found as f:
        found = f.args[0]
    assert found == expected
 
# B3. Resource handling inside a loop. For each name: log "open X"; if X == "bad" raise IOError and log
#     "error X" then move to the next name; otherwise log "use X". "close X" must ALWAYS be logged.
events = []
for name in ["a","bad","c"]:
    events.append(f"open {name}")
    try:
        if(name == "bad"):
            raise IOError()
    except IOError:
        events.append(f"error {name}")
    else:
        events.append(f"use {name}")
    finally:
        events.append(f"close {name}")
assert events == ["open a", "use a", "close a", "open bad", "error bad", "close bad", "open c", "use c", "close c"]
 
# B4. Parse "a,b" rows into int pairs. Bad rows (not exactly two fields, or not numbers) go to `rejected`
#     together with the NAME of the exception type that caught them.
rows = ["1,2", "3,x", "4,5,6", "7,8"]
good = []
rejected = []
for i in rows:
    try:
        pairs = i.split(",")
        if(len(pairs) != 2):
            raise ValueError
        new_tuple = ()
        for each in pairs:
            num = int(each)
            new_tuple += (num,)
        good.append(new_tuple)
    except ValueError as ve:
        rejected.append((i,type(ve).__name__))
assert good == [(1, 2), (7, 8)]
assert rejected == [("3,x", "ValueError"), ("4,5,6", "ValueError")]
 
# B5. try / except / else / finally bookkeeping: attempts counts EVERY token, ok counts the ones that
#     parsed (put that in `else`), bad counts the failures
tokens = ["1", "x", "3"]
attempts = ok = bad = 0
for i in tokens:
    try:
        num = int(i)
    except:
        bad+=1
    else:
        ok+=1
    finally:
        attempts +=1
assert (attempts, ok, bad) == (3, 2, 1)
 
# B6. Stop at the FIRST bad token. status is "completed" if all parse, else "aborted at <index>" (use for/else)
for tokens, expected in [(["1", "2", "3"], "completed"), (["1", "x", "3"], "aborted at 1")]:
    status = None
    for idx,token in enumerate(tokens):
        try:
            num = int(token)
        except ValueError:
            status = f"aborted at {idx}"
            break
    else:
        status = "completed"
    assert status == expected
 

 
print("--- PART C: explain in your own words ---")
# C1. In which order do except, else and finally run? Does finally run when the try block does `continue`/`break`/`return`?
# my answer: continue break is for loops , return meant below lines cant execute but ifinally execute if try successfully execute without exp else runs if throw except run
# C2. Compare the three ways to leave nested loops: flag, for/else/continue/break, exception (and later: a function with return).
# my answer: FLAG WE MANUALLY TOGGLE/FLIP FLAG VLAUE IF CHECK FOR FLAG TO BREAK for else contnue extra overhead for else and break defult to outer loop  function with reutrn not used yet
# C3. EAFP vs LBYL: explain "Easier to Ask Forgiveness than Permission" with int(token) vs token.isdigit().
# my answer: DONT KNOW
print("ALL CHECKS PASSED")


# ======================================================================
# range() as a lazy sequence   [Phase 6 - Loops]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: range arithmetic is the basis of cutting data into windows, chunks and shards without copying anything.
 
print("--- PART A: predict the output ---")
 
# A1
r = range(10, 0, -3)
print(r, len(r), r[1], r[-1], 7 in r, list(r[::-1]))
# my guess: 10,7,4,1  4 7  1  True [1,4,7,10]
 
# A2
try:
    range(1.5)
except TypeError:
    print("TypeError")
try:
    range(0, 5, 0)
except ValueError:
    print("ValueError")
try:
    range(3)[5]
except IndexError:
    print("IndexError")
# my guess:TypeError [0,1,2,3,4] IndexErr
 
# A3
print(range(0) == range(5, 5), range(0, 3) == [0, 1, 2], 10 ** 15 in range(10 ** 18), len(range(10 ** 18)))
# my guess: True  True True 180
 
# A4
print(list(range(5, -1, -2)), list(range(-5, -1)), sum(range(10 ** 6)))
# my guess:[5,3,1]  [-5,-4,-3,-2]  sum from 0 to 59 ( 59*30 ) n(n+1)/2
 
# A5
r = range(3)
it = iter(r)
print(list(it), list(it), list(r))
# my guess: [0,1,2] [] [0,1,2]
 
# A6
q = range(2, 20, 3)
print(q.start, q.stop, q.step, q.index(11), q.count(5))
# my guess: 2 20 3 3 1
 
print("--- PART B: code it ---")
 
# B1. Compute len(range(start, stop, step)) with arithmetic only (no range, no loop)
for start, stop, step in [(0, 10, 3), (10, 0, -3), (5, 5, 1), (5, 2, 1), (0, 1, 5), (-5, 5, 2), (10, -10, -7)]:
    n = None
    if(step>0 and start>=stop) or (step<0 and start<=stop):
        n=0
    else:
        total = abs(start-stop)
        step_abs = abs(step)
        modu = total%step_abs
        n = total//step_abs + (1 if modu > 0 else 0)
    assert n == len(range(start, stop, step)), (start, stop, step)
 
# B2. range cannot take floats. Build `n` evenly spaced floats from start to stop INCLUDING both ends
#     using integer indexes (avoid adding a float step repeatedly). The last value must equal stop exactly.
for start, stop, n, expected in [(0, 1, 5, [0.0, 0.25, 0.5, 0.75, 1.0]), (0, 10, 3, [0.0, 5.0, 10.0]), (2, 2, 1, [2.0])]:
    grid = []
    if n <= 0:
        grid = []
        break
    if n == 1:
        grid = [float(start)]
        break
    step = (stop-start) / (n-1)
    grid = [ start + i * step for i in range(n)]
    assert grid == expected
 
# B3. Overlapping windows of size k, and non-overlapping chunks of size k (the last chunk may be shorter)
data = [1, 2, 3, 4, 5, 6, 7]
k = 3
windows = []
chunks = []
for i in range(len(data)-k + 1):
    windows.append(data[i:i+k])
temp=0
for i in range(len(data)//k + (1 if len(data)//k>0 else 0)):
    chunks.append(data[temp:temp+k])
    temp+=3

assert windows == [[1, 2, 3], [2, 3, 4], [3, 4, 5], [4, 5, 6], [5, 6, 7]]
assert chunks == [[1, 2, 3], [4, 5, 6], [7]]
 
# B4. Slicing a range gives a range (not a list). Get every 5th number from 10 up to 49, and the reversed range.
r = range(100)
sub = rev = None
sub = r[10:50:5]
rev = r[100::-1]
assert sub == range(10, 50, 5) and isinstance(sub, range)
assert rev == range(99, -1, -1) and rev[0] == 99
 
# B5. How many multiples of 7 are there below 10**12? Answer in O(1) memory and instant time (no loop)
multiples = len(range(7,10**12,7))
assert multiples == 142857142857
 
# B6. Record "ok" or the exception name for each call of range(*args)
outcomes = []
test_args = [
    (5,),           # ok
    ("5",),         # TypeError (string instead of int)
    (1, 5, 0),      # ValueError (step cannot be 0)
    (),             # TypeError (missing required argument)
    (1, 10, 2)      # ok
]
outcomes = []
for args in test_args:
    try:
        range(*args)
        outcomes.append("ok")
    except Exception as e:
        outcomes.append(type(e).__name__)
assert outcomes == ["ok", "TypeError", "ValueError", "TypeError", "ok"]
assert outcomes == ["ok", "TypeError", "ValueError", "TypeError", "ok"]
 
# B7. Walk a grid along its anti-diagonals (cells with the same row+column), top-right to bottom-left
grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
diagonals = []
dicts={}
for i,row in enumerate(grid):
    for j,col in enumerate(row):
        dicts.setdefault(i+j,[]).append(col)
diagonals = list(dicts.values())
assert diagonals == [[1], [2, 4], [3, 5, 7], [6, 8], [9]]
 
# B8. Split range(n) into k consecutive ranges whose sizes differ by at most 1 (bigger ones first).
#     No lists of numbers may be built.
for n, k, expected in [
    (10, 3, [range(0, 4), range(4, 7), range(7, 10)]),
    (9, 3, [range(0, 3), range(3, 6), range(6, 9)]),
    (2, 4, [range(0, 1), range(1, 2), range(2, 2), range(2, 2)]),
]:
    shards = []
    base, rem = divmod(n, k)  # base = n // k, rem = n % k
    start = 0

    for i in range(k):
        size = base + (1 if i < rem else 0)
        stop = start + size
        shards.append(range(start, stop))
        start = stop

    assert shards == expected

 
print("--- PART C: explain in your own words ---")
# C1. Why is `for i in range(len(items))` usually a code smell in Python? When is it still the right tool?
# my answer:  yes
# C2. range(10**12) is created instantly. What does a range object actually store, and what operations stay O(1)?
# my answer: range alays only store start,stop,step any bulk rnage o(1) time
print("ALL CHECKS PASSED")


# ======================================================================
# Nested loops, itertools and complexity   [Phase 6 - Loops]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: Nested loops are the slow reference version of most array computations: you must be able to write them, see their cost, and replace them.
 
from itertools import product, combinations, permutations
 
print("--- PART A: predict the output ---")
 
# A1
print([(i, j) for i in range(2) for j in range(i, 2)])
# my guess: [(0,0),(0,1),(1,1)]
 
# A2
print(list(product("ab", repeat=2)))
# my guess: ["ab","ba"] wrong
 
# A3
print(list(combinations([1, 2, 3], 2)), len(list(permutations(range(4), 2))))
# my guess: [(1, 2), (1, 3), (2, 3)] 12 
 
# A4
out = []
for i in range(2):
    for i in range(3):
        out.append(i)
print(out)
# my guess: [0,1,2,0,1,2]
 
# A5
print(any(x > 2 for x in range(5)), all([]), any([]), sum(1 for _ in range(10)))
# my guess: True True False 10
 
# A6
grid = [[1, 2], [3, 4]]
print([x for row in grid for x in row], [[x * 2 for x in row] for row in grid], list(zip(*grid)))
# my guess: [1,2,3,4]  [[2,4],[6,8]]  [[1,3],[2,4]]
 
print("--- PART B: code it ---")
 
# B1. All dice triples (each die 1..3) that add up to 6, in product order, using itertools.product
triples = [pair for pair in product([1,2,3],repeat=3) if sum(pair) == 6]
assert triples == [(1, 2, 3), (1, 3, 2), (2, 1, 3), (2, 2, 2), (2, 3, 1), (3, 1, 2), (3, 2, 1)]
 
# B2. Two numbers adding to target in ONE pass with a dict (O(n), not a nested loop).
#     Return (earlier_index, later_index) of the pair whose LATER index is smallest, else None.
for nums, target, expected in [([2, 7, 11, 15], 9, (0, 1)), ([3, 2, 4], 6, (1, 2)), ([3, 3], 6, (0, 1)), ([1, 2], 10, None)]:
    pair = None
    complement_dict = {}
    for idx,val in enumerate(nums):
        complement = target-val
        if complement in complement_dict:
            pair = complement_dict.get(complement),idx
            break
        complement_dict[val] = idx
    assert pair == expected
 
# B3. Is the square grid a "Latin square" (every row and every column holds 1..n exactly once)?
for grid, expected in [([[1, 2], [2, 1]], True), ([[1, 2], [1, 2]], False), ([[1, 2, 3], [3, 1, 2], [2, 3, 1]], True)]:
    is_latin = None
    n=len(grid)
    if not all(len(row) == n for row in grid):
        is_latin=False
        break
    target = set(range(1,n+1))
    is_latin = all(set(row) == target for row in grid) and all(set(col)==target for col in zip(*grid))
    assert is_latin == expected
 
# B4. Multiply two matrices with a triple loop AND with zip/sum; the answers must agree
A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]
loops = [[[0] for _ in range(2)] for _ in range(2)]
zipped = None
#loops

for r,row in enumerate(A):
    for c,col in enumerate(zip(*B)):
        sums = 0
        for idx,root in enumerate(col):
            sums += row[idx]*root
        loops[r][c] = sums


#zip/sum

cols = list(zip(*B))
zipped = [[sum(a * b for a, b in zip(row, col)) for col in cols] for row in A]
assert loops == zipped == [[19, 22], [43, 50]]
 
# B5. Detect the shared-row bug: do any two rows of the grid be the SAME object?
shared = [[0] * 2] * 2
independent = [[0] * 2 for _ in range(2)]
shares_shared = shares_independent = None
shares_shared = shared[0] is shared[1]
shares_independent = independent[0] is independent[1]
assert shares_shared is True and shares_independent is False
 
# B6. Pairs of points at most 5 apart, each pair considered once (use combinations and math.dist)
import math
points = [(0, 0), (3, 4), (6, 8), (10, 10)]
close_pairs = None
combs = combinations(points,2)
close_pairs = [(x,y) for x,y in combs if math.dist(x,y) <= 5]
assert len(close_pairs) == 3
 
# B7. All right-angled integer triples a <= b <= c <= 30 (a*a + b*b == c*c), sorted by (c, a)
triples = None
not_sorted = ((x,y,z) for x,y,z in combinations(range(1,31),3) if (x*x)+(y*y) == z*z)
triples = tuple(sorted(not_sorted,key=lambda x:(x[2],x[0])))
assert len(triples) == 11 and triples[0] == (3, 4, 5) and triples[-1] == (18, 24, 30)
 
# B8. Moving average of window size k, two ways: a nested loop (cost n*k) and a running sum (cost n)
values = [1.0, 2.0, 3.0, 4.0, 5.0, 6.0]
k = 3
slow = []
fast = []
for idx in range(len(values)-k+1):
    sums=0
    for val in values[idx:idx+k]:
        sums += val
    slow.append(sums/k)

run_sum=0
s=0
for idx,val in enumerate(values):
    run_sum += val
    if(idx>=k-1):
        fast.append(run_sum/k)
        run_sum-=values[idx-k+1]
assert slow == [2.0, 3.0, 4.0, 5.0] and len(fast) == 4 and all(math.isclose(a, b) for a, b in zip(slow, fast))
 
# B9. Edge-safe neighbours: for a cell (r, c) add up the 8 surrounding cells, ignoring ones outside the grid
grid = [[1, 0, 1], [0, 1, 0], [1, 1, 0]]
max_r=max_c=2
for r, c, expected in [(0, 0, 1), (1, 1, 4), (2, 2, 2), (0, 1, 3)]:
    count = 0
    dirs = ((-1,-1),(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1))
    for dir in dirs:
        row = r+dir[0]
        col = c+dir[1]
        if 0<=row<=max_r and 0<=col<=max_c:
            count+=grid[row][col]
    assert count == expected
 
print("--- PART C: explain in your own words ---")
# C1. Which nested-loop patterns are O(n^2) and what do you replace them with when n is a million?
# my answer: iterate from start to end aptterns , replce with zip and sum
# C2. [[0]*3]*3 vs [[0]*3 for _ in range(3)]: explain with object identity (B5).
# my answer: shallow copy and deepcopy , first one shallow copy only so its object is identity
print("ALL CHECKS PASSED")


# ======================================================================
# DAY 26 | enumerate()   [Phase 6 - Loops]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: Pairing an item with its position is how you keep track of where things came from (line numbers, record ids, ordering).
 
from io import StringIO
 
print("--- PART A: predict the output ---")
 
# A1
try:
    reversed(enumerate("ab"))
except TypeError:
    print("TypeError")
# my guess: TypeError since enumerate return tuples
 
# A2
e = enumerate("ab")
print(list(e), list(e))
# my guess: [(0,"a"),(1,"b")] [] exhausted
 
# A3
for i, (a, b) in enumerate(zip("xy", [10, 20])):
    print(i, a, b)
# my guess: 0 ("x",10)  1 ("y",20)
 
# A4
print(list(enumerate("ab", -1)), dict(enumerate("ab")), max(enumerate([3, 9, 2]), key=lambda p: p[1]))
# my guess: [(-1 ,"a") (0,"b")] {0:'a',1""b"}  (1,9)
 
# A5
items = [1, 2, 3]
for i, x in enumerate(items):
    if i == 0:
        items.append(4)
print(len(items), i)
# my guess: 4 3
 
# A6
print(sum(i * x for i, x in enumerate([5, 5, 5], 1)), list(enumerate({"a", "a"})))
# my guess: 30 [(0,"a")]
 
print("--- PART B: code it ---")
 
# B1. Indexes that would sort the list (stable), and the first and last index of the maximum
values = [30, 10, 20, 10]
argsorts = sorted(enumerate(values),key=lambda k:k[1])
argsort = [i for i,v in argsorts]
assert argsort == [1, 3, 2, 0]
values = [3, 9, 2, 9, 5]
first_max = last_max = None
maxi=max(values)
all_idxes_of_max = [i for i,v in enumerate(values) if v==maxi]
first_max,last_max = all_idxes_of_max[0],all_idxes_of_max[-1]
assert (first_max, last_max) == (1, 3)
 
# B2. Index of every word: word -> list of positions
text = "to be or not to be"
positions = {}
for i,v in enumerate(text.split()):
    positions.setdefault(v,[]).append(i)
assert positions == {"to": [0, 4], "be": [1, 5], "or": [2], "not": [3]}
 
# B3. Keep the ORIGINAL line numbers (starting at 1) of the lines that are not blank
lines = ["a", "", "b", "  ", "c"]
numbered = []
for i,v in enumerate(lines,start=1):
    if v.isalpha():
        numbered.append((i,v))
assert numbered == [(1, "a"), (3, "b"), (5, "c")]
 
# B4. Compare two strings: (index of the first difference or None, total number of differences).
#     Extra characters in the longer string count as differences and the first one is at min(len).
for a, b, expected in [("abc", "abc", (None, 0)), ("abc", "abd", (2, 1)), ("abc", "ab", (2, 1)), ("kitten", "sitting", (0, 3))]:
    first_diff, total = None, 0
    for i in range(min(len(a),len(b))):
        if(a[i] != b[i]):
            total+=1
            if(first_diff is None):
                first_diff = i
    diff = max(len(a),len(b))-min(len(a),len(b))
    total += diff
    if(diff > 0 and first_diff is None):
        first_diff = min(len(a),len(b))
    assert (first_diff, total) == expected
 
# B5. Files iterate lazily line by line and keep the "\n". Number the lines of this text as "1:a", "2:b", ...
text = "a\nb\nc"
numbered = [f"{i}:{v}" for i,v in enumerate(text.split("\n"),start=1)]
assert numbered == ["1:a", "2:b", "3:c"]
 
# B6. Drop the items at positions in `drop` in one pass (no deleting while looping)
items = ["a", "b", "c", "d", "e"]
drop = {1, 3}
kept = None
for i,v in enumerate(items):
    if(i in drop):
        items[i]="-"
kept = [s for s in items if s!="-"]
assert kept == ["a", "c", "e"]
 
# B7. Peaks: positions strictly higher than BOTH neighbours (ends can't be peaks). Use zip + enumerate.
nums = [1, 3, 2, 5, 4, 4, 6, 1]
peaks = []
for i,v in enumerate(nums):
    if(0 < i < len(nums)-1 and nums[i-1] < v > nums[i+1]):
        peaks.append(i)
assert peaks == [1, 3, 6]
 
# B8. Deal the items out to k buckets in turn (round robin)
items = list("abcdefg")
k = 3
buckets = [[] for _ in range(k)]
for i,v in enumerate(items):
    buckets[i%k].append(v)
assert buckets == [["a", "d", "g"], ["b", "e"], ["c", "f"]]
 
# B9. Keep every 5th item (positions 0, 5, 10, ...) aside and the rest separate, in one pass each
items = list(range(12))
held = []
rest = []
for i in range(0,12):
    if i%5 == 0:
        held.append(i)
    else:
        rest.append(i)
assert held == [0, 5, 10] and len(rest) == 9 and sorted(held + rest) == items
 
print("--- PART C: explain in your own words ---")
# C1. enumerate is lazy and single-use. Which two things in A1/A2 show that, and how do you reverse an enumerate?
# my answer: enumerate return tuples k,v need to parse with lsit to reverse then using reverse is enough
# C2. In A5 the loop ran 4 times though the list started with 3 items. What does that say about iterating a live list?
# my answer: list is mutables so once changed its size increases so loop thrugh it size increased thats it
print("ALL CHECKS PASSED")

# ======================================================================
# zip(), zip_longest, strict   [Phase 6 - Loops]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: Parallel sequences (inputs and answers, names and values) must stay aligned. zip walks them together, and misalignment fails silently.
 
import random
from itertools import zip_longest, chain
 
print("--- PART A: predict the output ---")
 
# A1
try:
    list(zip([1, 2], [1], strict=True))
except ValueError:
    print("ValueError")
# my guess:ValueError since strict=Ture both should eqal length
 
# A2
print(list(zip_longest([1, 2, 3], "ab", fillvalue="-")))
# my guess: [(1,'a'),(2,'b'),(3,"-")]
 
# A3
it = iter(range(6))
print(list(zip(it, it)))
# my guess: [(0,1),(2,3),(4,5)]
 
# A4
a = [1, 2, 3]
b = zip(a)
a.append(4)
print(list(b))
# my guess:[(1,),(2,),(3,),(4,)]
 
# A5
print(list(zip("ab", "cd", "ef")), list(zip(*zip("ab", "cd"))))
# my guess: [('a','c','e'),('b','d','f')]  ["ab","cd"]
 
# A6
d = dict(zip(["a", "b", "a"], [1, 2, 3]))
print(d, sorted(zip([2, 1, 2], ["b", "z", "a"])))
# my guess: {"a":3,"b";2}  [(1, 'z'), (2, 'a'), (2, 'b')]
 
print("--- PART B: code it ---")
 
# B1. Record "ok" or "ValueError" for each pair when zipping with strict=True
results = []
item1=[[1,2],[2,3]]
item2=[[1,2],[2,4,3]]
for i in [item1,item2]:
    try:
        x=list(zip(i[0],i[1],strict=True))
    except ValueError as ve:
        results.append(type(ve).__name__)
    else:
        results.append("ok")
assert results == ["ok", "ValueError"]
 
# B2. Group a list into tuples of 3 using zip(*[iter(data)] * 3); the incomplete tail is dropped,
#     so recover it separately as `leftover`
data = list(range(7))
grouped = leftover = None
it=iter(data)
grouped = list(zip(*[it]*3))
leftover = data[len(grouped)*3:]
assert grouped == [(0, 1, 2), (3, 4, 5)] and leftover == [6]
 
# B3. Names ordered by score DESCENDING, ties alphabetical (names and scores are separate lists)
names = ["Ann", "Bob", "Cy", "Di"]
scores = [90, 78, 90, 55]
totals = zip(names,scores)
rankings = sorted(totals,key=lambda k:(-k[1],k[0]))
ranking = [x for x,y in rankings]
assert ranking == ["Ann", "Cy", "Bob", "Di"]
 
# B4. Transpose ragged rows, padding the gaps with None
rows = [[1, 2, 3], [4], [5, 6]]
transposed = None
transposed = [list(col) for col in zip_longest(*rows)]
assert transposed == [[1, 4, 5], [2, None, 6], [3, None, None]]
 
# B5. Where does a new run of equal letters start? (indexes where an item differs from the one before it)
items = "aabbbc"
boundaries = []
for k,v in enumerate(items):
    if(k>0):
        if(v != items[k-1]):
            boundaries.append(k)
assert boundaries == [2, 5]
run_lengths = [b - a for a, b in zip([0] + boundaries, boundaries + [len(items)])]
assert run_lengths == [2, 3, 1]
 
# B6. Three columns -> a dict of dicts
keys = ["a", "b"]
xs = [1, 2]
ys = [10, 20]
table = None
common=["x","y"]
grid=[xs,ys]
trans=[list(cols) for cols in zip(*grid)]
dict1=dict(zip(common,trans[0]))
dict2=dict(zip(common,trans[1]))
nest_dict = [dict1,dict2]
table = dict(zip(keys,nest_dict))
assert table == {"a": {"x": 1, "y": 10}, "b": {"x": 2, "y": 20}}
 
# B7. Transpose with zip(*rows, strict=True) so a ragged grid is REPORTED instead of silently truncated
for rows, expected in [([[1, 2], [3, 4]], [(1, 3), (2, 4)]), ([[1, 2], [3]], "ragged")]:
    out = None
    try:
        out=out = list(zip(*rows, strict=True))
    except Exception:
        out="ragged"
    assert out == expected
 
# B8. Interleave two lists (a1, b1, a2, b2, ...) and append whatever is left of the longer one
a = [1, 2, 3]
b = ["x", "y"]
merged = None
sentinel=object()
merge=zip_longest(a, b, fillvalue=sentinel)
merged = [x for r in merge for x in r if x is not sentinel]
assert merged == [1, "x", 2, "y", 3]
 
# B9. Shuffle two matching lists in the SAME random order, reproducibly (seed 0). Shuffle the list of
#     positions, then use it to rebuild both lists. The same seed must always give the same order.
inputs = ["a", "b", "c", "d", "e"]
answers = [1, 2, 3, 4, 5]
order = list(range(5))
shuffled_inputs = shuffled_answers = None
# TODO: your code here
assert sorted(shuffled_inputs) == inputs and shuffled_inputs != inputs
assert all(answers[inputs.index(x)] == y for x, y in zip(shuffled_inputs, shuffled_answers))
again = list(range(5))
random.Random(0).shuffle(again)
assert again == order
 
print("--- PART C: explain in your own words ---")
# C1. zip silently truncates. Name two ways to make a length mismatch loud.
# my answer: strcit=Ture and zip_longest padding
# C2. How does zip(*[iter(data)] * 3) group items in threes? (Think: one iterator, three references.)
# my answer: * 3 next(it) calls three times zip () tuples them 
print("ALL CHECKS PASSED")


# ======================================================================
# List comprehensions, generator expressions   [Phase 7 - Comprehensions]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: Comprehensions and generator expressions transform data in one readable line; generators let you process more data than fits in memory.
 
from itertools import islice
from collections import Counter
 
print("--- PART A: predict the output ---")
 
# A1
g = (x * x for x in range(3))
print(list(g), list(g), type(g).__name__)
# my guess: (0,1,4) [] Tuple
 
# A2
print([(x, y) for x in "ab" for y in range(2) if y or x == "a"])
# my guess: [(a,0),(a,1),(b,1)]
 
# A3
print([y for x in range(5) if (y := x * x) % 2 == 0])
# my guess: [0,4,16]
 
# A4
fs = [lambda: i for i in range(3)]
print([f() for f in fs])
# my guess: [2,2,2]
 
# A5
try:
    max([])
except ValueError:
    print("ValueError")
print(max([], default=-1), sum([]), any([]), all([]))
# my guess:
 
# A6
data = ["1", "x", "3"]
try:
    print([int(s) for s in data])
except ValueError as e:
    print("failed:", e)
# my guess: 1 failed: ValueError
 
# A7
print([i for i in range(3)] == list(range(3)), sum(x for x in range(4)), [x for x in "ab"] * 2)
# my guess: True 6 ['a','b','a','b']
 
print("--- PART B: code it (single comprehension unless told otherwise) ---")
 
# B1. Flatten three levels of nesting
deep = [[[1, 2], [3]], [[4]]]
flat = [x for row in deep for col in row for x in col]
assert flat == [1, 2, 3, 4]
 
# B2. Keep tokens that are whole numbers, including negatives: "-3" counts, "4.5" and "x" don't.
#     (careful: "-3".isdigit() is False)
tokens = ["12", "-3", "4.5", "x", "7"]
numbers = []
for token in tokens:
    try:
        if(token.startswith("-")):
            num = int(token[1:])
        else:
            num=int(token)
    except ValueError:
        pass
    else:
        numbers.append(int(token))
assert numbers == [12, -3, 7]
 
# B3. Remove duplicates but keep first-seen order, with the dict-keys idiom
items = [3, 1, 3, 2, 1]
unique = None
dicts={}
for i,v in enumerate(items):
    dicts[v] = dicts.get(v,0)+1
unique=list(dicts.keys())
assert unique == [3, 1, 2]
 
# B4. Lazy generator over 10**12 items: take the first three WITHOUT building a list, then continue
gen = (n * n for n in range(10 ** 12))
first_three = after = None
first_three = list(islice(gen,3))
after = next(gen)
assert first_three == [0, 1, 4] and after == 9
 
# B5. Matrix facts with comprehensions: main diagonal, anti-diagonal, max of each row, max of each column
m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
n = len(m)
diag = [m[i][i] for i in range(n)]
anti = [m[i][n - 1 - i] for i in range(n)]
row_max = [max(row) for row in m]
col_max = [max(col) for col in zip(*m)]
assert (diag, anti, row_max, col_max) == ([1, 5, 9], [3, 5, 7], [3, 6, 9], [7, 8, 9])
 
# B6. Top two most [frequent words (ties alphabetical). Build counts with a dict comprehension,
#     then check yourself against collections.Counter
words = "the cat the dog the cat a".split()
counts = top_two = None
counts = {w: words.count(w) for w in set(words)}
top_two = sorted(counts.items(), key=lambda x: (-x[1], x[0]))[:2]

assert top_two == [("the", 3), ("cat", 2)]
assert Counter(words).most_common(2) == top_two
assert Counter(words).most_common(2) == top_two
 
# B7. Clamp every value into [0, 10] using a chained conditional expression
lo, hi = 0, 10
values = [-5, 3, 12, 10, 0]
clamped = [x if lo <= x <= hi else lo if x<lo else hi for x in values ]
assert clamped == [0, 3, 10, 10, 0]
 
# B8. A comprehension cannot contain try/except. Write a tiny helper that returns None on bad input,
#     then use it inside the comprehension
tokens = ["1", "x", "3"]
parsed = None

def parse_int(token):
    try:
        return int(token)
    except ValueError:
        return None


parsed = [parse_int(t) for t in tokens]

assert parsed == [1, None, 3]
assert parsed == [1, None, 3]
 
 
print("--- PART C: explain in your own words ---")
# C1. [A for x in data if cond]  vs  [A if cond else B for x in data]: what does each do?
# my answer: one cond , 2 cond
# C2. List comprehension vs generator expression: memory, speed to first item, and reuse (A1, B4).
# my answer: comprehnsion inline cond an be resue while gen is speed one time use not reuse
# C3. When should you NOT write a comprehension?
# my answer: complex loop logic
print("ALL CHECKS PASSED")


# ======================================================================
# Dict and set comprehensions, Counter, defaultdict   [Phase 7 - Comprehensions]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: Counting, grouping and lookup tables are built with dict/set comprehensions; shared-mutable-value bugs here corrupt results quietly.
 
from collections import Counter, defaultdict
from itertools import groupby
 
print("--- PART A: predict the output ---")
 
# A1
d = dict.fromkeys("ab", [])
d["a"].append(1)
print(d)
# my guess: {'a":[1],"b":[1]}
 
# A2
print({**{"a": 1, "b": 2}, **{"b": 3, "c": 4}}, {"a": 1} | {"a": 9})
# my guess: {"a": 1, "b": 3, "c": 4}   {"a": 9}
  
# A3
try:
    {[1]: 2}
except TypeError:
    print("TypeError")
print({(1, 2): "pt", frozenset({1, 2}): "fs"}[frozenset([2, 1])])
# my guess: TypeError: unhashable type: 'list  same  TypeError 'frozenset' object is not subscriptable
 
# A4
a = {"x": 1, "y": 2}
b = {"y": 2, "z": 3}
print(sorted(a.keys() & b.keys()), sorted(a.items() & b.items()), sorted(a.keys() - b.keys()))
# my guess: {"x","y","z"}  [('y':2)] ["x"]
 
# A5
print({n % 3: n for n in range(7)}, {n: n % 3 for n in range(4)})
# my guess: {0: 6, 1: 4, 2: 5}  {0:0,1:1,2:2,3:0}  
 
# A6
c = Counter("abracadabra")
dd = defaultdict(list)
dd["k"].append(1)
print(c.most_common(2), dict(dd), dd["missing"])
# my guess: [('a', 5), ('b', 2)] {}'k':1}[ ]
 
# A7
print(sorted({len(w) for w in ["a", "bb", "cc"]}), {x for x in range(3)} == {2, 1, 0})
# my guess: [1,2]  True
 
print("--- PART B: code it ---")
 
# B1. Give every key its OWN empty list (fix the bug from A1) with a dict comprehension
keys = ["a", "b", "c"]
buckets = {k:[] for k in keys}
buckets["a"].append(1)
assert buckets == {"a": [1], "b": [], "c": []}
 
# B2. Invert a dict whose values repeat: value -> list of keys
original = {"a": 1, "b": 2, "c": 1}
inverted = defaultdict(list)
for k,v in original.items():
    inverted[v].append(k)
assert inverted == {1: ["a", "c"], 2: ["b"]}
 
# B3. Merge two dicts adding the values of shared keys (one comprehension over the union of the keys)
a = {"x": 1, "y": 2}
b = {"y": 10, "z": 3}
merged = {k:a.get(k,0)+b.get(k,0) for k in a.keys()|b.keys()}
assert merged == {"x": 1, "y": 12, "z": 3}
 
# B4. A nested dict comprehension: table[i][j] = i * j for i, j in 1..3
table = {i : {j:i*j for j in range(1,4)} for i in range(1,4)}
assert table[3][2] == 6 and len(table) == 3 and table[1] == {1: 1, 2: 2, 3: 3}
 
# B5. Counter arithmetic: what is left of "banana" after removing the letters of "ban"?
#     And anagram test via Counter equality
diff = Counter("banana")-Counter("ban")
assert diff == Counter({"a": 2, "n": 1})
for w1, w2, expected in [("listen", "silent", True), ("abc", "abd", False)]:
    same = Counter(w1) == Counter(w2)
    assert same == expected
 
# B6. Unordered pairs: (1, 2) and (2, 1) are the same pair. Build the set of distinct pairs with frozenset
pairs = [(1, 2), (2, 1), (3, 4), (4, 3), (1, 2)]
unique = set()
for pair in pairs:
    if frozenset(pair) not in unique:
        unique.add(frozenset(pair))
assert len(unique) == 2 and frozenset({2, 1}) in unique
 
# B7. Which required keys are missing (sorted list)? And what does data["b"] raise, and with what argument?
data = {"a": 1, "c": 3}
required = {"a", "b", "c"}
missing = raised_key = None
missing = sorted(required - data.keys())
raised_key=missing[0]
assert missing == ["b"] and raised_key == "b"
 
# B8. Return a dict ordered by value DESC then key ASC (dicts remember insertion order)
d = {"b": 2, "a": 2, "c": 5, "d": 1}
ordered = dict(sorted(d.items(),key=lambda k:(-k[1],k[0])))
assert list(ordered) == ["c", "a", "b", "d"]
 
# B9. Index of the LAST and of the FIRST occurrence of each letter, with one comprehension each
last_index = {}
first_index = {}
s="hello"
for idx,char in enumerate(s):
    if char not in first_index:
        first_index[char] = idx
    last_index[char] = idx
assert last_index == {"h": 0, "e": 1, "l": 3, "o": 4}
assert first_index == {"h": 0, "e": 1, "l": 2, "o": 4}
 
# B10. itertools.groupby only groups CONSECUTIVE equal items. Count runs in "aabbaa" as (letter, length),
#      then count per letter after sorting.
text = "aabbaa"
consecutive = [(key, len(list(group))) for key, group in groupby(text)]
grouped_sorted = [(key, len(list(group))) for key, group in groupby(sorted(text))]
assert consecutive == [("a", 2), ("b", 2), ("a", 2)] and grouped_sorted == [("a", 4), ("b", 2)]
 
print("--- PART C: explain in your own words ---")
# C1. dict.fromkeys(keys, []) vs {k: [] for k in keys}: why do they differ?
# my answer:  since fromkey of mutbales all keys point mae refe of mutbale sos changing on affect modifes all keys vlaues comprehension assign each mutbael vvaleus to eahc keys
# C2. When do you reach for defaultdict(list), Counter, and plain dict.setdefault?
# my answer: ??? Counter used for word count setdefault if key missing it set default value
# C3. Keys must be hashable. Why is a tuple OK but a list not? What do you use for a set of sets?
# my answer: tuple is immutbale so hash not cange whilelsit is mutbales modificaiton changes a=hashe sin dict dict is set si key isvlaues ar sets

print("ALL CHECKS PASSED")

"""


# ======================================================================
# Robustness checkpoint: exceptions, iterators, generators, numerics   [Phase 8 - Checkpoint]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: This day ties together error reporting, streaming, numerical safety and reproducibility: what a research script needs to be trusted.
 
import random
from bisect import bisect_left, bisect_right
 
print("--- PART A: mixed predictions ---")
 
# A1
g = (x for x in range(3))
print(next(g), sum(g), next(g, "done"))
# my guess: 0  3 "done"
 
# A2
def first_item():
    for i in range(3):
        try:
            return i
        finally:
            print("cleanup", i)
 
print(first_item())
# my guess:"cleanup" 0
#           0
 
# A3
print(sorted({3, 1, 2}, reverse=True), sorted("bca"), sorted([(1, "b"), (1, "a")]))
# my guess: [3,2,1]  ["a","b","c"] [(1,"a"),(1,"b")]
 
# A4
x = [1, 2, 3]
y = x
x += [4]
x = x + [5]
print(x, y)
# my guess: [1,2,3,4,5] [1,2,3,4]
 
# A5
print(0.1 * 3 == 0.3, round(0.5), round(1.5), round(2.5), -7 // 2, int("  42 "), bool("0"))
# my guess: Flase 0 2 2 -4 42 True
 
# A6
print([1, 2, 3][5:], "abc"[::-1], (1, 2) + (3,), tuple([1]), type((1)), "x" in "xyz")
# my guess:  []  "cba" (1,2,3)  (1,) int  True
 
print("--- PART B: robustness projects ---")
 
# P1. Parse CSV-like lines after a header. Each row must have exactly 2 fields, a non-empty name and an int
#     age. Good rows become {"name", "age"} dicts. Bad rows go to `errors` as (line_number, reason) with
#     reason "fields", "name" or "age" (line numbers start at 2 because line 1 is the header).
lines = ["name,age", "Ann,30", "Bob,x", "Cy", "Di,41,extra", ",22"]
good = []
errors = []
for i,v in enumerate(lines[1:],start=2):
    item=v.split(",")
    if len(item)==2:
        if item[0].isalpha() == False:
            errors.append((i,"name"))
        else:
            try:
                item[1]=int(item[1])
            except ValueError:
                errors.append((i,"age"))
            else:
                good.append(dict(zip(lines[0].split(","),item)))
    else:
        errors.append((i,"fields"))
assert good == [{"name": "Ann", "age": 30}]
assert errors == [(3, "age"), (4, "fields"), (5, "fields"), (6, "name")]
 
# P2. Retry with exponential backoff: delays start at `base`, double after each failed attempt but never
#     exceed `cap`. Try at most max_attempts times; status is "ok" on first success else "gave up".
#     (delays lists the wait after every FAILED attempt)
base, cap, max_attempts = 1, 5, 4
for outcomes, expected_delays, expected_status in [
    (["fail", "fail", "fail", "ok"], [1, 2, 4], "ok"),
    (["fail"] * 6, [1, 2, 4, 5], "gave up"),
    (["ok"], [], "ok"),
]:
    delays = []
    delay = base
    for outcome in outcomes[:max_attempts]:
        if outcome == "ok":
            status = "ok"
            break
        delays.append(delay)
        delay = min(delay * 2, cap)
    else:
        status = "gave up"

    assert (delays, status) == (expected_delays, expected_status)

 
# P3. Write your own iterator class: Countdown(3) yields 3, 2, 1 then stops; once used up it stays empty.
class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value
c = Countdown(3)
assert list(c) == [3, 2, 1]
assert list(c) == []
assert [x for x in Countdown(2)] == [2, 1]
 
# P4. A generator function batches(seq, size) that yields consecutive slices (last one may be shorter),
#     without ever building the full list of batches in memory
def batches(num_list,batch):
    gen = (num_list[i:i+batch] for i in range(0,len(num_list),batch))
    return gen
assert list(batches([1, 2, 3, 4, 5, 6, 7], 3)) == [[1, 2, 3], [4, 5, 6], [7]]
g = batches(range(10 ** 9), 4)
assert list(next(g)) == [0, 1, 2, 3] and list(next(g)) == [4, 5, 6, 7]
assert list(batches([], 3)) == []
 
# P5. Mean and (population) variance in ONE pass without storing the data (Welford's update):
#     n += 1; delta = x - mean; mean += delta / n; m2 += delta * (x - mean); variance = m2 / n
import math
data = [2, 4, 4, 4, 5, 5, 7, 9]
n = 0
mean = 0.0
m2 = 0.0
variance = None
for x in data:
    n += 1
    delta = x - mean            # Difference from the OLD mean
    mean += delta / n           # Update running mean
    m2 += delta * (x - mean)    # Multiply OLD diff by NEW diff

variance = m2 / n
assert math.isclose(mean, 5.0) and math.isclose(variance, 4.0)
assert math.isclose(mean, 5.0) and math.isclose(variance, 4.0)
 
# P6. Numerically safe log(sum(exp(v))): the naive version overflows for big numbers. Show that the
#     naive sum raises OverflowError, then compute the stable one by subtracting the maximum first.
import math

values = [1000.0, 1001.0, 1002.0]
naive_failed = False
stable = None

# 1. Prove naive log(sum(exp(v))) overflows
try:
    math.log(sum(math.exp(v) for v in values))
except OverflowError:
    naive_failed = True

# 2. Compute numerically stable Log-Sum-Exp
m = max(values)
stable = m + math.log(sum(math.exp(v - m) for v in values))

assert naive_failed and math.isclose(stable, 1002.4076059644, rel_tol=1e-10)

 
# P7. Write lower and upper insertion points with your own binary search (no bisect), duplicates included,
#     and check them against bisect_left / bisect_right
from bisect import bisect_left, bisect_right

def lower_bound(data, target):
    l, r = 0, len(data)
    while l < r:
        mid = l + (r - l) // 2
        if data[mid] >= target:
            r = mid
        else:
            l = mid + 1
    return l

def upper_bound(data, target):
    l, r = 0, len(data)
    while l < r:
        mid = l + (r - l) // 2
        if data[mid] > target:
            r = mid
        else:
            l = mid + 1
    return l

sorted_data = [1, 2, 2, 2, 5, 8]
for target, exp_left, exp_right in [(2, 1, 4), (0, 0, 0), (9, 6, 6), (5, 4, 5), (3, 4, 4)]:
    left = lower_bound(sorted_data, target)
    right = upper_bound(sorted_data, target)
    assert (left, right) == (exp_left, exp_right)
    assert (left, right) == (bisect_left(sorted_data, target), bisect_right(sorted_data, target))

 
# P8. Flatten arbitrarily nested lists WITHOUT recursion (a stack of iterators). Strings are leaves.
for nested, expected in [
    ([1, [2, [3, [4]], 5], [], 6], [1, 2, 3, 4, 5, 6]),
    (["ab", ["cd"]], ["ab", "cd"]),
    ([], []),
]:
    flat = []
    stack = [iter(nested)]
    while stack:
        try:
            item = next(stack[-1])
        except StopIteration:
            stack.pop()
        else:
            if isinstance(item, list):
                stack.append(iter(item))
            else:
                flat.append(item)
    assert flat == expected

 
 
print("--- PART C: explain in your own words ---")
# C1. One line each: (1) why iterators are single-use (2) which exceptions to catch and which never to swallow
#     (3) match vs if/elif (4) // and % on negatives, int vs float precision (5) leaving nested loops
#     (6) `is None` vs `== None` (7) == vs is (8) why sorted(set(x)) instead of list(set(x))
# my answer: genrators and itrs  2.valeuerror typeerror 3.if/elif is nested simple logic for huge list of if match need can use amtch statement 4.% choose denominator sign also // towards -inf 5.break statements  with else 
# 6.== None check vlaue it has no vlaue is None check memory of singleton  7.is addr check == vlaue check  8.sorted by defualt gives a lists but lsit(set)turnlists of set not sorted
# C2. Name three silent failures in Python loops/containers (no error is raised, the answer is just wrong).
# my answer: overwrite merge dict , shallow copy
# C3. Which exercise in Days 21-29 taught you the most? Which one would you redo from memory in a week?
# my answer: everything
print("ALL CHECKS PASSED")