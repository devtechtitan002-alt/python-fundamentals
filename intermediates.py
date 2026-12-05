

"""

# Essential intermediate in python

# Mutability vs. Immutability


# mutable objects can be changed in-place after they created vs objects cannot changed once , modifying them creates a brand-new object memory
# Mutable (list) - memory ID stays the same
nums = [1, 2, 3]
print(id(nums))       # e.g., 140234890
nums.append(4)
print(id(nums))       # Same ID! Modified in-place.

# Immutable (string) - memory ID changes
word = "hi"
print(id(word))       # e.g., 140235112
word = word + "!"
print(id(word))       # Different ID! New string created.



# Object References and Assignment
# variable do not store values dorectly it acts as labels pointing to objects in memory


a = [10, 20]
b = a              # b points to the SAME list as a

b.append(30)
print(a)           # Output: [10, 20, 30] (a is also affected!)
print(a is b)      # Output: True (both reference the same object)



#  Shallow Copy vs. Deep Copy

#  copy.copy - copies the outer containers but inner nested objects are still shared ref
#  copy.deepcopy - recursively copies everything both inner and outer objects completely independent

import copy

original = [[1, 2], [3, 4]]

shallow = copy.copy(original)
deep = copy.deepcopy(original)

original[0][0] = 99

print("Original:", original)  # [[99, 2], [3, 4]]
print("Shallow: ", shallow)   # [[99, 2], [3, 4]] -> Inner list changed!
print("Deep:    ", deep)      # [[1, 2], [3, 4]]  -> Completely safe!



#  Iterables and Iterators

#  Any object you can loop over (has __iter__()), such as a list, str, or tuple. and An object that tracks state and produces one item at a time using next() (has both __iter__() and __next__()). Raises StopIteration when exhausted.

colors = ["red", "green"]      # Iterable
it = iter(colors)              # Convert to an Iterator

print(next(it))                # Output: red
print(next(it))                # Output: green
# print(next(it))              # Raises StopIteration error



# Generators and yield


# A generator is a special function that uses yield instead of return. It pauses execution, saves its state, and produces values lazily (one by one), saving huge amounts of memory.

def count_up_to(n):
    num = 1
    while num <= n:
        yield num              # Pauses here and returns num
        num += 1

gen = count_up_to(3)
for val in gen:
    print(val)                 # Output: 1, then 2, then 3


#  Exceptions: try, except

# Used to catch and handle runtime errors gracefully so your program doesn't crash.

try:
    num = int("abc")           # Causes ValueError
    result = 10 / num
except ValueError:
    print("Invalid number format!")
except ZeroDivisionError:
    print("Cannot divide by zero!")


# else finally raise

# else: Runs only if the try block succeeded without any exceptions.
# finally: Always runs (whether an error occurred or not)—ideal for cleanup.
# raise: Manually triggers an exception.


def withdraw(amount):
    if amount <= 0:
        raise ValueError("Amount must be positive")  # Manually raise error

try:
    withdraw(50)
except ValueError as e:
    print("Error:", e)
else:
    print("Withdrawal successful!")                  # Runs if no error
finally:
    print("Transaction session closed.")             # Always runs



# File Handling: Reading

# Use open(filename, "r") to read text files.

# read(): Reads the entire file as one string.
# readline(): Reads one line at a time.
# readlines(): Returns a list of all lines.

file = open("notes.txt", "r")
content = file.read()          # Reads full content
print(content)
file.close()                   # Must close manually if not using 'with'


#  File Handling: Writing and Appending

# Write mode ("w"): Creates a new file, or overwrites existing content completely.
# Append mode ("a"): Adds new content to the end of the file without erasing existing data.

# Overwrites file (or creates it)
f = open("notes.txt", "w")
f.write("Line 1: Hello\n")
f.close()

# Adds to the end of the file
f = open("notes.txt", "a")
f.write("Line 2: World\n")
f.close()


#  Context Managers: with

# No need to call f.close() — Python does it automatically!
with open("notes.txt", "r") as f:
    for line in f:
        print(line.strip())





# ======================================================================
# Mutability vs immutability   [Phase 11 - Memory model]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: datasets, configs and results are shared between many functions. Knowing exactly which objects can
# change in place (list, dict, set) and which cannot (int, str, tuple, frozenset) tells you what can be corrupted and what is a safe key.
print("--- PART A: predict the output ---")
 
# A1
a = [1]
b = a
a += [2]
print(b)
t = (1,)
u = t
t += (2,)
print(u, t)
# my guess: [1,2] (1,) (1,2)
 
# A2
s = "ab"
id_before = id(s)
s += "c"
print(id(s) == id_before)
L = [1]
id_before = id(L)
L += [2]
print(id(L) == id_before)
# my guess: False  True  ( immutable and mutable )
 
# A3
t = ([1], 2)
t[0].append(9)
print(t)
# my guess: ([1,9],2)
 
# A4
d = {}
d[(1, 2)] = "ok"
d[frozenset({1})] = "fs"
print(d)
# my guess: {(1,2):"ok", frozenset({1}):"fs"}
 
# A5
x = [3, 1, 2]
y = x.sort()
z = sorted(x)
print(y, z, x)
# my guess: None [1,2,3] [1,2,3]
 
# A6
s = "hello"
print(s.upper(), s, s.replace("l", "L", 1), s)
# my guess: "HELLO" "hello" "heLlo" "hello"
 
# A7
a = [1, 2]
b = a[:]
print(a == b, a is b)
c = (1, 2)
d = (1, 2)
print(c == d)
# my guess: True  False  True
 
# A8
n = 5
m = n
m += 1
print(n, m)
p = [1]
q = p
q = q * 2
print(p, q)
# my guess: 5 6  [1] [1,1]
 
print("--- PART B: code it ---")
 
# B1. add_tag(tags, tag): tags is a TUPLE. Return a NEW tuple with tag added at the end; the original cannot change.
def add_tag(tags, tag):
    if not tags:
        return (tag,)
    return tags + (tag,)
original = ("a",)
assert add_tag(original, "b") == ("a", "b") and original == ("a",) and add_tag((), "x") == ("x",)
 
# B2. bump(values): add 1 to every item and return a NEW object of the SAME type (list in -> list out, tuple in -> tuple out).
def bump(values): 
    toRet = type(values)()
    for i in values:
        if isinstance(values,list):
            toRet.append(i+1)
        elif isinstance(values,tuple):
            toRet = toRet + (i+1,)
    return toRet
assert bump([1, 2]) == [2, 3] and bump((1, 2)) == (2, 3) and bump(()) == () and bump([]) == [] and isinstance(bump((5,)), tuple)
 
# B3. frozen(d): d maps names to lists. Return a NEW dict mapping the same names to TUPLES (an immutable snapshot).
import copy
def frozen(d):
    return {k:tuple(v) for k,v in d.items()}
live = {"a": [1, 2], "b": []}
snap = frozen(live)
live["a"].append(3)
assert snap == {"a": (1, 2), "b": ()} and live["a"] == [1, 2, 3] and frozen({}) == {}
 
# B4. swap_items(t, i, j): a NEW tuple with items i and j swapped (tuples cannot be changed in place). i == j is allowed.
def swap_items(t, i, j):
    temp_list = list(t)
    temp_list[i],temp_list[j]=temp_list[j],temp_list[i]
    return tuple(temp_list)
assert swap_items((1, 2, 3), 0, 2) == (3, 2, 1) and swap_items((1, 2), 1, 1) == (1, 2) and swap_items(("a",), 0, 0) == ("a",)
 
# B5. normalize_inplace(values): rescale the SAME list to 0.0 .. 1.0 (smallest -> 0.0, largest -> 1.0) and return None.
#     Empty list: nothing happens. All values equal: every item becomes 0.0.
def normalize_inplace(values):
    if not values:
        return  # Implicitly returns None

    low = min(values)
    high = max(values)
    span = high - low

    for i in range(len(values)):
        if span == 0:
            values[i] = 0.0
        else:
            values[i] = (values[i] - low) / span

vals = [2, 4, 6]
same = vals
assert normalize_inplace(vals) is None and vals == [0.0, 0.5, 1.0] and vals is same
flat = [3, 3]
normalize_inplace(flat)
empty = []
normalize_inplace(empty)
assert flat == [0.0, 0.0] and empty == []
 
# B6. reverse_words(s): the words of s in reverse order, joined by single spaces, as a NEW string (strings cannot change).
def reverse_words(text):
    strgs = text
    strgs = strgs.strip()
    res = " ".join(strgs.split()[::-1])
    return res
text = "  to be  or not "
assert reverse_words(text) == "not or be to" and text == "  to be  or not " and reverse_words("") == ""
 
# B7. count_tag_sets(taglists): count how often each SET of tags occurs, ignoring order and repeats inside a list.
#     Use frozenset as the dict key.
def count_tag_sets(taglists):
    res = {}
    for tag in taglists:
        res[frozenset(tag)] = res.get(frozenset(tag),0)+1
    return res
assert count_tag_sets([["a", "b"], ["b", "a"], ["a"], ["a", "a"]]) == {frozenset({"a", "b"}): 2, frozenset({"a"}): 2}
assert count_tag_sets([]) == {} and count_tag_sets([[]]) == {frozenset(): 1}
 
# B8. freeze_rows(grid): a tuple of tuples with the same numbers. It must be hashable and independent of later changes to grid.
def freeze_rows(grid):
    temp=copy.deepcopy(grid)
    return tuple(tuple(row) for row in temp)
grid = [[1, 2], [3, 4]]
fz = freeze_rows(grid)
grid[0][0] = 99
assert fz == ((1, 2), (3, 4)) and hash(fz) == hash(((1, 2), (3, 4))) and freeze_rows([]) == ()
 
# B9. is_mutable_type(x): True for a list, dict, set or bytearray; False for int, float, bool, str, bytes, tuple, frozenset, None.
def is_mutable_type(x):
    return True if (isinstance(x,list) or isinstance(x,dict) or isinstance(x,set) or isinstance(x,bytearray)) else False
assert [is_mutable_type(v) for v in [[1], {}, set(), bytearray(b"a")]] == [True, True, True, True]
assert [is_mutable_type(v) for v in [1, 1.5, True, "s", b"b", (1,), frozenset(), None]] == [False] * 8
 
print("--- PART C: explain in your own words ---")
# C1. Why does `t += (2,)` in A1 leave u unchanged while `a += [2]` changes b?
# my answer: since tuple is immutable but list is mutable
# C2. Why must dict keys and set items be hashable, and why can a tuple like ([1], 2) not be a key even though tuples are immutable?
# my answer:  since dict use key as hashes for faster lookup and unique key by hashes so each key should be unique for fast loop sinc eimutbale can be changed often hash so cant be key also tuple ([1],2) tuple[0] is mutbale so not be key
# C3. List the immutable and mutable built-in types you know, and say which common methods return None because they mutate in place.
# my answer: int,float,str,tuple  mutable list,dict  method : sort
print("ALL CHECKS PASSED")




# ======================================================================
# Object references and assignment   [Phase 11 - Memory model]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: assignment never copies. Two names for one list, rows that are secretly the same object, or a registry
# of "separate" lists that is actually one list are the classic ways experiment code changes data it should not touch.
print("--- PART A: predict the output ---")
 
# A1
a = b = []
a.append(1)
print(b)
a = b = 0
a += 1
print(a, b)
# my guess:[1] 1 0
 
# A2
x = [1]
y = [x, x]
y[0].append(2)
print(y)
z = [[1]] * 2
z[0].append(5)
print(z)
# my guess: [[1,2],[1,2]]   [[1,5],[1,5]]
 
# A3
a = [1]
b = a
del a
print(b)
print("a" in globals())
# my guess: [1] False
 
# A4
a = []
b = []
print(a == b, a is b)
# my guess:  True  False
 
# A5
def f(x):
    x = x + [1]
    return x
 
L = [0]
M = f(L)
print(L, M, L is M)
# my guess: [0]  [0,1]  False
 
# A6
a = [1, 2, 3]
b = a
a = a + [4]
print(b)
a = [1, 2, 3]
b = a
a += [4]
print(b)
# my guess:  [1, 2, 3]  [1, 2, 3, 4]
 
# A7
d = {"k": [1]}
e = dict(d)
e["k"].append(2)
e["new"] = 0
print(d, e)
# my guess:  {"k": [1,2]}   {"k": [1,2] , "new",0}
 
# A8
x = None
y = None
print(x is y, id(None) == id(None))
# my guess: True  True
 
print("--- PART B: code it ---")
 
# B1. fresh_grid(h, w): h rows of w zeros whose rows are INDEPENDENT lists. h = 0 gives [].
def fresh_grid(h, w):
    if h==0:
        return[]
    return [[0 for _ in range(w)] for _ in range(h)]
g = fresh_grid(2, 3)
g[0][0] = 1
assert g == [[1, 0, 0], [0, 0, 0]] and fresh_grid(0, 5) == [] and fresh_grid(2, 0) == [[], []]
 
# B2. count_distinct_objects(items): how many DIFFERENT objects (by identity, not by value) are in the list.
def count_distinct_objects(items):
    unique_set=set()
    count=0
    for i in items:
        if id(i) in unique_set:
            continue
        unique_set.add(id(i))
        count+=1
    return count
p, q = [1], [1]
assert count_distinct_objects([p, p, q]) == 2 and count_distinct_objects([]) == 0 and count_distinct_objects([p, p, p]) == 1
 
# B3. append_to_all(lists, x): append x to EVERY list in `lists` (a list that appears twice gets it twice). Return None.
def append_to_all(lists, x):
    unique_dict={}
    for i in lists:
        unique_dict.setdefault(id(i),i).append(x)
    return
a1, b1 = [], []
assert append_to_all([a1, b1, a1], 1) is None and a1 == [1, 1] and b1 == [1]
 
# B4. unique_objects(lists): the distinct list OBJECTS (by identity) in first-seen order (two equal but separate lists both stay).
def unique_objects(lists):
    res=[]
    set_temp=set()
    for i in lists:
        if id(i) in set_temp:
            continue
        set_temp.add(id(i))
        res.append(i)
    return res
m, n = [1], [1]
res = unique_objects([m, n, m])
assert len(res) == 2 and res[0] is m and res[1] is n and unique_objects([]) == []
 
# B5. swap_contents(a, b): afterwards list a holds b's old items and list b holds a's old items (same list objects). Return None.
def swap_contents(a2, b2):
    a2[:],b2[:]=b2[:],a2[:]
a2, b2 = [1, 2], ["x"]
ida, idb = id(a2), id(b2)
assert swap_contents(a2, b2) is None and a2 == ["x"] and b2 == [1, 2] and (id(a2), id(b2)) == (ida, idb)
e1, e2 = [], [1]
swap_contents(e1, e2)
assert e1 == [1] and e2 == []
 
# B6. reset_to(target, source): make list target hold the items of source WITHOUT rebinding (same target object);
#     later changes to source must not affect target.
def reset_to(target, source):
    target[:]=source
target = [9, 9, 9]
alias = target
source = [1, 2]
reset_to(target, source)
source.append(3)
assert target == [1, 2] and alias is target and alias == [1, 2]
 
# B7. share_or_copy(a): return the tuple (alias, copy): alias is the SAME list object, copy is an independent list with the same items.
def share_or_copy(a):
    cp = a[:]
    al=a
    return al,cp 
base = [1, 2]
al, cp = share_or_copy(base)
base.append(3)
assert al is base and cp == [1, 2] and cp is not base and al == [1, 2, 3]
 
# B8. build_registry(names): dict name -> its OWN empty list (not one shared list).
from collections import defaultdict
def build_registry(names):
    res=defaultdict(list)
    for key in names:
        res[key]
    return res
reg = build_registry(["a", "b"])
reg["a"].append(1)
assert reg == {"a": [1], "b": []} and build_registry([]) == {}
 
print("--- PART C: explain in your own words ---")
# C1. What does an assignment like b = a really do, and why is "variables are labels" a better picture than "variables are boxes"?
# my answer: since its just labels for object since all are objects in python so
# C2. Explain `is` vs `==` and give one safe use of `is`.
# my answer: = check vlaues and is check address
# C3. Why does [[0] * 3] * 2 give rows that change together, and what does `del a` actually delete?
# my answer: shallow copy of 2x3 matrices of 0 yes it delete from lsit
print("ALL CHECKS PASSED")



# ======================================================================
# Shallow copy vs deep copy   [Phase 11 - Memory model]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: to run a variation of an experiment you copy its config; a shallow copy shares nested lists, so editing
# the "copy" silently changes the original. You must know which copy tool is deep enough, and what deep copy costs.
import copy
 
print("--- PART A: predict the output ---")
 
# A1
a = [[1], [2]]
b = a.copy()
b[0].append(9)
b.append([3])
print(a, b)
# my guess:  [[1,9], [2]]   [[1,9], [2] ,[3]]
  
# A2
a = [[1]]
c = copy.deepcopy(a)
c[0].append(2)
print(a, c)
# my guess: [[1]]  [[1,2]]
 
# A3
a = [1, 2]
print(a[:] == a, a[:] is a, list(a) is a, a.copy() is a)
# my guess:  True  False  False  False
 
# A4
t = (1, [2])
print(copy.copy(t) is t, copy.deepcopy(t) is t)
# my guess:  True  False
 
# A5
d = {"k": [1]}
e = d.copy()
f = copy.deepcopy(d)
d["k"].append(2)
print(e, f)
# my guess:  {"k": [1,2]}  {"k": [1]}
 
# A6
a = [1]
a.append(a)
print(a)
b = copy.deepcopy(a)
print(b[1] is b, b is a)
# my guess: [1,[1]]  False False
 
# A7
d = {"k": [1]}
print(dict(d)["k"] is d ["k"], {**d}["k"] is d["k"], copy.deepcopy(d)["k"] is d["k"])
# my guess:  True   True  False
 
# A8
x = [1, 2]
y = x[:]
y[0] = 99
print(x)
# my guess:  [1,2]
 
print("--- PART B: code it ---")
 
# B1. copy_rows(grid): an independent copy of a list of lists WITHOUT the copy module.
def copy_rows(grid):
    return [row[:] for row in grid]
orig = [[1, 2], [3]]
cp = copy_rows(orig)
cp[0].append(9)
assert orig == [[1, 2], [3]] and cp == [[1, 2, 9], [3]] and copy_rows([]) == []
 
# B2. clone(data): a fully independent copy of any nested data.
import copy
def clone(data):
    return copy.deepcopy(data)
nested = {"a": [1, {"b": [2]}]}
c2 = clone(nested)
c2["a"][1]["b"].append(3)
assert nested == {"a": [1, {"b": [2]}]} and c2["a"][1]["b"] == [2, 3]
 
# B3. with_setting(config, section, key, value): a NEW config where config[section][key] = value (the section is created if missing).
#     The original config must not change, not even its nested parts.
def with_setting(config, section, key, value):
    if not config:
        return {section:{key:value}}
    cfg_temp = copy.deepcopy(config)
    cfg_temp[section][key] = value
    return cfg_temp
cfg = {"model": {"layers": [1, 2]}, "seed": 0}
new = with_setting(cfg, "model", "size", 5)
assert new == {"model": {"layers": [1, 2], "size": 5}, "seed": 0} and cfg == {"model": {"layers": [1, 2]}, "seed": 0}
new["model"]["layers"].append(3)
assert cfg["model"]["layers"] == [1, 2] and with_setting({}, "s", "k", 1) == {"s": {"k": 1}}
 
# B4. shares_inner(data): data is a dict {"k": [...]}. Return (shallow_shares, deep_shares): whether copy.copy(data)["k"] and
#     copy.deepcopy(data)["k"] are the SAME object as data["k"].
def shares_inner(data):
    shallow = data.copy()
    deep = copy.deepcopy(data)
    return shallow["k"] is data["k"],deep["k"] is data["k"]
assert shares_inner({"k": [1]}) == (True, False) and shares_inner({"k": []}) == (True, False)
 
# B5. merge_configs(base, override): a NEW dict. For keys whose value is a dict in BOTH, merge those two dicts one level deep;
#     otherwise the override value wins. The result must share NO nested objects with base or override.
import copy

def merge_configs(base, override):
    temp = copy.deepcopy(base)
    for k, v in override.items():
        if k in temp and isinstance(temp[k], dict) and isinstance(v, dict):
            temp[k].update(copy.deepcopy(v))
        else:
            temp[k] = copy.deepcopy(v)
    return temp

base = {"a": {"x": 1, "y": 2}, "b": [1]}
over = {"a": {"y": 9}, "b": [2], "c": {"z": 1}}
res = merge_configs(base, over)
assert res == {"a": {"x": 1, "y": 9}, "b": [2], "c": {"z": 1}}
res["a"]["x"] = 5
res["c"]["z"] = 7
res["b"].append(3)
assert base == {"a": {"x": 1, "y": 2}, "b": [1]} and over == {"a": {"y": 9}, "b": [2], "c": {"z": 1}} and merge_configs({}, {}) == {}
 
# B6. snapshot_history(history): history is a list of flat dicts (numbers/strings only). Return a list of COPIES of those dicts.
def snapshot_history(history):
    return copy.deepcopy(history)
hist = [{"step": 1, "loss": 0.5}]
snap = snapshot_history(hist)
hist[0]["loss"] = 0.1
hist.append({"step": 2})
assert snap == [{"step": 1, "loss": 0.5}] and snapshot_history([]) == []
 
# B7. swap_rows_copy(grid, i, j): a NEW grid with rows i and j swapped. The original is unchanged and the new rows are independent copies.
def swap_rows_copy(grid, i, j):
    temp=copy.deepcopy(grid)
    temp[i],temp[j]=temp[j],temp[i]
    return [row.copy() for row in temp]
g = [[1], [2], [3]]
s = swap_rows_copy(g, 0, 2)
s[1].append(99)
assert s == [[3], [2, 99], [1]] and g == [[1], [2], [3]] and swap_rows_copy([[1]], 0, 0) == [[1]]
 
# B8. needs_deep(data): True when a SHALLOW copy of the list is NOT enough, i.e. when any item is a list, dict or set.
def needs_deep(data):
    return any(isinstance(datum,(list,dict,set)) for datum in data)
assert needs_deep([1, "a", (1, 2)]) is False and needs_deep([[1]]) is True and needs_deep([]) is False and needs_deep([1, {"a": 1}]) is True
 
print("--- PART C: explain in your own words ---")
# C1. Name five shallow-copy tools. What do they all share with the original?
# my answer: .copy()  
# C2. When is a shallow copy enough, and what does deepcopy cost or handle (A6)?
# my answer: shallow copy is enough when changing in .copy() label need to be reflected in assigned label , deepcopy trade off recursively checks
# C3. Why does copy.copy((1, [2])) return the same tuple, and what does that teach about copying immutable objects?
# my answer: since .copy() is shallow so return (1's obj,[1]'s object) , immutbales copies give same 
print("ALL CHECKS PASSED")






# ======================================================================
# Iterables and iterators   [Phase 12 - Iterators and generators]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: data streams (files, shards, generators) are iterators: one pass, no length, no indexing. Telling an iterable
# (restartable) from an iterator (used up) explains many "my data vanished the second time" bugs.
from collections.abc import Iterable, Iterator
from itertools import chain, islice
 
print("--- PART A: predict the output ---")
 
# A1
it = iter([1, 2, 3])
print(next(it), next(it), list(it), list(it))
# my guess:1  2 [3] []
 
# A2
L = [1, 2]
print(iter(L) is L, iter(L) is iter(L), (it := iter(L)) is iter(it))
# my guess: False False True 
 
# A3
s = "ab"
it = iter(s)
for ch in it:
    break
print(list(it))
# my guess: ['b']
 
# A4
print(sum(x for x in range(3)), type(range(3)).__name__, type(iter(range(3))).__name__)
# my guess: 3  range  range_iterator
 
# A5
d = {"a": 1, "b": 2}
print(list(d), list(iter(d)), [k for k in d.items()])
# my guess:  ['a','b']  ["a","b]  [("a",1), ("b", 2)]
 
# A6
en = enumerate("ab")
print(next(en), iter(en) is en, list(en))
# my guess: (0,'a')  True  [(1,'b')]
 
# A7
it = iter([1, 2, 3])
print(2 in it, list(it))
# my guess: True [3]
 
# A8
it = iter([])
print(next(it, "empty"))
# my guess: "empty"
 
# A9
L = [1, 2, 3]
r = reversed(L)
L.append(4)
print(list(r))
# my guess:
 
print("--- PART B: code it ---")
 
# B1. class Countdown(start): an ITERATOR that yields start, start-1, ..., 1. It is used up after one pass (nothing for start <= 0).
#     (an iterator needs __iter__ returning itself and __next__ raising StopIteration at the end)
class Countdown:
    def __init__(self, start):
        self.start = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.start <= 0:
            raise StopIteration
        current = self.start
        self.start -= 1
        return current

c = Countdown(3)
assert list(c) == [3, 2, 1] and list(c) == [] and list(Countdown(0)) == [] and iter(c) is c
 
# B2. class Squares(n): an ITERABLE (restartable): every for loop over it gives 0, 1, 4, ..., (n-1)**2 from the start.
#     __iter__ must return a FRESH iterator each time (a generator method is the easy way).
class Squares:
    def __init__(self, n):
        self.n = n

    def __iter__(self):
        for i in range(self.n):
            yield i ** 2


sq = Squares(4)
assert list(sq) == [0, 1, 4, 9] and list(sq) == [0, 1, 4, 9] and list(Squares(0)) == [] and iter(sq) is not iter(sq)
 
# B3. take(iterable, n): the first n items as a list. It must consume EXACTLY n items from an iterator (n <= 0 consumes nothing).
def take(it, n):
    if isinstance(it,list):
        return it[:n]
    res=[]
    if n<=0:
        return res
    try:
        for _ in range(n):
            res.append(next(it))
    except StopIteration:
        return res
    return res
it = iter(range(10))
assert take(it, 3) == [0, 1, 2] and next(it) == 3
it2 = iter(range(5))
assert take(it2, 0) == [] and next(it2) == 0 and take([1, 2], 5) == [1, 2] and take([], 2) == []
 
# B4. pairs(iterable): list of consecutive pairs [(x0, x1), (x1, x2), ...]; works for ANY iterable, even a one-shot iterator.
#     Fewer than 2 items -> []. Items like 0 or None are normal values.
def pairs(iterable):
    it = iter(iterable)
    try:
        prev=next(it)
    except StopIteration:
        return []
    res=[]
    for curr in it:
        res.append((prev,curr))
        prev=curr
    return res
assert pairs([1, 2, 3]) == [(1, 2), (2, 3)] and pairs([]) == [] and pairs([5]) == [] and pairs(iter("abc")) == [("a", "b"), ("b", "c")]
assert pairs([0, None]) == [(0, None)]
 
# B5. first(iterable, default=None) and last(iterable, default=None) for ANY iterable (last must read everything).
def first(iterable, default=None):
    it=iter(iterable)
    res=default
    try:
        res=next(it)
    except StopIteration:
        return res

    return res
def last(iterable, default=None):
    if not iterable:
        return default
    it = iter(iterable)
    res=0
    try:
        for i in it:
            res=i
    except StopIteration:
        pass
    return res
assert first([0, 1]) == 0 and first([], "d") == "d" and last([1, 2, 3]) == 3 and last([], 9) == 9 and last(iter([None]), 1) is None
 
# B6. is_iterable(x) and is_iterator(x) using collections.abc (Iterable, Iterator).
def is_iterable(v):
    return isinstance(v,Iterable)
def is_iterator(x):
    return isinstance(x,Iterator)
assert [is_iterable(v) for v in ([1], "a", 5, iter([]), range(2))] == [True, True, False, True, True]
assert [is_iterator(v) for v in (iter([]), [], (x for x in []), range(3), open)] == [True, False, True, False, False]
 
# B7. chunked(iterable, size): list of lists of up to size items, for ANY iterable (also generators). size <= 0 -> [].
def chunked(iterable, size):
    if size<=0:
        return []
    it=iter(iterable)
    res=[]
    while chunk := list(islice(it, size)):
        res.append(chunk)
    return res
assert chunked(range(5), 2) == [[0, 1], [2, 3], [4]] and chunked((x for x in "abc"), 2) == [["a", "b"], ["c"]]
assert chunked([], 3) == [] and chunked([1], 0) == [] and chunked([1, 2], -1) == []
 
# B8. merge_sorted(a, b): merge two SORTED iterables (lists or iterators) into one sorted list, reading each item once.
def merge_sorted(a, b):
    return sorted(chain(iter(a),iter(b)))
assert merge_sorted([1, 3, 5], [2, 4]) == [1, 2, 3, 4, 5] and merge_sorted([], [1]) == [1] and merge_sorted([0, 0], [0]) == [0, 0, 0]
assert merge_sorted(iter([1, 4]), iter([2, 3])) == [1, 2, 3, 4] and merge_sorted([], []) == []
 
# B9. count_items(iterable): how many items, for ANY iterable, without len(). Note that it uses up an iterator.
def count_items(iterable):
    length=0
    try:
        for i in iterable:
            length+=1
    except StopIteration:
        pass
    return length
it = iter(range(4))
assert count_items(it) == 4 and list(it) == [] and count_items([]) == 0 and count_items("abc") == 3
 
print("--- PART C: explain in your own words ---")
# C1. What is the difference between an iterable and an iterator? What does a for loop do with each?
# my answer: iterable - somthign able to iterate items inside it , iterator is used for iterbale to iterate , for iterable loop - iterate for iterator for loop tracks isnide elements
# C2. Why can you loop over a list twice but not over iter(list) or a generator twice (A1, A3, A7)?
# my answer: iterator si one stream copy
# C3. Why use next(it, sentinel) with `object()` instead of None or 0 as the default (B4, B8)?
# my answer: None or 0 has immutable also not unique maybe clash so sentinel() uniqueness
print("ALL CHECKS PASSED")


 

# ======================================================================
# Generators and yield   [Phase 12 - Iterators and generators]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: data loaders, sliding windows and endless random streams are generators. They keep state between values
# and compute lazily, so you can process more data than memory holds and stop as soon as you have enough.
from collections import deque
from itertools import islice
 
print("--- PART A: predict the output ---")
 
# A1
def g1():
    yield 1
    yield 2
 
print(list(g1()), list(g1()))
# my guess: [1,2]  [1,2]
 
# A2
gen = (x for x in range(3))
print(next(gen), list(gen), list(gen))
# my guess: 0 [1,2]  []
 
# A3
def g3():
    print("start")
    yield 1
    print("end")
 
it = g3()
print("created")
print(next(it))
print(list(it))
# my guess: created start 1 end []
 
# A4
def echo():
    received = yield "ready"
    yield received
 
e = echo()
print(next(e), e.send("hi"))
# my guess:  ready  hi
 
# A5
def g5():
    yield from [1, 2]
    yield 3
 
print(list(g5()))
# my guess: [1,2,3]
 
# A6
def noisy():
    for i in range(3):
        print("make", i)
        yield i
 
for v in noisy():
    print("use", v)
# my guess: make 0 use 0  make 1 use 1 make 2 use 2
 
# A7
def naturals():
    n = 0
    while True:
        yield n
        n += 1
 
print(list(islice(naturals(), 4)))
# my guess: infinte loop
 
# A8
x = 1
g = (x * i for i in range(2))
x = 10
print(list(g))
# my guess: [0,10]
 
# A9
print(type(g1).__name__, type(g1()).__name__, sum(n * n for n in range(4)))
# my guess: function  generator  14
 
print("--- PART B: code it ---")
 
# B1. fibonacci(): an ENDLESS generator of 0, 1, 1, 2, 3, 5, ...
def fibonacci():
    a,b=0,1
    while True:
        yield a
        b,a=a+b,b
assert list(islice(fibonacci(), 10)) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
 
# B2. read_in_chunks(seq, size): generator of consecutive slices of length size (the last may be shorter); size <= 0 yields nothing.
#     It must work lazily on range(10**9).
def read_in_chunks(seq, size):
    if size<=0:
        return
    for i in range(0,len(seq),size):
        yield seq[i:i+size]
assert list(read_in_chunks([1, 2, 3, 4, 5], 2)) == [[1, 2], [3, 4], [5]] and list(read_in_chunks([], 3)) == [] and list(read_in_chunks([1], 0)) == []
big = read_in_chunks(range(10 ** 9), 3)
assert list(next(big)) == [0, 1, 2] and list(next(big)) == [3, 4, 5]
 
# B3. running_mean(values): generator yielding the mean of everything seen so far, for ANY iterable (no values -> yields nothing).
def running_mean(values):
    total = 0
    for count, val in enumerate(values, start=1):
        total += val
        yield total / count

assert list(running_mean([2, 4, 9])) == [2.0, 3.0, 5.0] and list(running_mean([])) == [] and list(running_mean(iter([5]))) == [5.0]
 
# B4. unique(iterable): generator yielding each item the FIRST time it appears (items are hashable), working on iterators too.
def unique(iterable):
    set_map=set()
    for i in iterable:
        if i not in set_map:
            set_map.add(i)
            yield i
assert list(unique([3, 1, 3, 2, 1])) == [3, 1, 2] and list(unique("aabbc")) == ["a", "b", "c"] and list(unique([])) == [] and list(unique(iter([0, 0, 1]))) == [0, 1]
 
# B5. window(iterable, k): generator of tuples of k consecutive items (use deque(maxlen=k)). k <= 0 or fewer than k items yields nothing.
def window(iterable, k):
    if k<= 0 or not iterable:
        return []
    window = deque(maxlen=k)
    for i in iterable:
        window.append(i)
        if len(window) >= k:
            yield tuple(window)
assert list(window([1, 2, 3, 4], 2)) == [(1, 2), (2, 3), (3, 4)] and list(window([1, 2], 5)) == [] and list(window([1, 2], 0)) == []
assert list(window((x for x in range(3)), 3)) == [(0, 1, 2)] and list(window([], 1)) == []
 
# B6. interleave(*iterables): generator taking one item from each iterable in turn until ALL are used up (shorter ones just drop out).
from itertools import zip_longest
def interleave(*iterables):
    sentinel = object()
    for grp in zip_longest(*iterables,fillvalue=sentinel):
        for item in grp:
            if item is not sentinel:
                yield item
assert list(interleave([1, 2, 3], "ab", [])) == [1, "a", 2, "b", 3] and list(interleave()) == [] and list(interleave([0], [None])) == [0, None]
 
# B7. take_while(predicate, iterable): generator yielding items until the first one for which predicate is False.
def take_while(predicate, iterable):
    for item in iterable:
        if predicate(item):
            yield item
        else:
            return
assert list(take_while(lambda n: n < 20, fibonacci())) == [0, 1, 1, 2, 3, 5, 8, 13] and list(take_while(bool, [1, 0, 2])) == [1] and list(take_while(bool, [])) == []
 
# B8. A lazy pipeline: evens(it) yields the even numbers of it, squares(it) yields the squares. numbers() (given) logs what it produces.
#     Take just TWO results of squares(evens(numbers())) with islice: only the numbers 0, 1, 2 may be produced.
log = []
 
def numbers():
    for n in range(100):
        log.append(n)
        yield n
 
def evens(it):
    for num in it:
        if num%2  == 0:
            yield num
def squares(it):
    for nums in it:
        yield nums*nums

first_two = list(islice(squares(evens(numbers())), 2))
assert first_two == [0, 4] and log == [0, 1, 2]
 
# B9. flatten(x): generator yielding every non-list/tuple item of arbitrarily nested lists/tuples, in order, using `yield from`.
#     Strings count as single items.
def  flatten(x):
    for iters in x:
        if isinstance(iters,(list,tuple)):
            yield from flatten(iters)
        else:
            yield iters
assert list(flatten([1, [2, [3, [4]], 5], [], "ab"])) == [1, 2, 3, 4, 5, "ab"] and list(flatten([])) == [] and list(flatten([[], [[]]])) == []
 
print("--- PART C: explain in your own words ---")
# C1. What happens when you call a generator function, and when does its body actually run (A3, A6)?
# my answer: its retuns generator object , when inside generator object next(gen) run generator object's body
# C2. Generator vs list: compare memory, speed to the first item, reuse, and when each is right (A2, B1, B8).
# my answer: since list is huge memory for even small list but generator is lazy loader so o(1) space so it underhood using maht formula to generator each item aziliy once its iterator scros item can get bak but list tiem whenveer we need we  can access
# C3. What do `yield from` and a generator expression do, and why did A8 print [0, 10]?
# my answer: yiled from return iterables instead of single item so when that returne drecived for it in recieved run bakcend for this gen condition matched for only two rcords also when whole run what is x valus is taken consideration
print("ALL CHECKS PASSED")




# ======================================================================
# Exceptions: try, except   [Phase 13 - Errors and files]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: messy files, missing keys and bad numbers are normal. Catching the NARROWEST error you can handle keeps the
# run alive on bad records without hiding real bugs.
print("--- PART A: predict the output ---")
 
# A1
try:
    int("x")
except ValueError:
    print("bad")
# my guess: bad
 
# A2
try:
    [][0]
except IndexError as err:
    print(type(err).__name__, err)
# my guess: IndexError  index Out of range
 
# A3
d = {}
try:
    d["k"]
except KeyError as err:
    print("missing", err)
# my guess: missing  k
 
# A4
try:
    1 / 0
except (ZeroDivisionError, ValueError):
    print("math")
# my guess: math
 
# A5
try:
    int("x")
except Exception:
    print("exception")
except ValueError:
    print("value")
# my guess:  exception ( sicne excetion class is base so if wan to catch specifically want to give befor bae class )
 
# A6
def f():
    try:
        return int("5")
    except ValueError:
        return -1
 
def g():
    try:
        return int("five")
    except ValueError:
        return -1
 
print(f(), g())
# my guess: 5  -1
 
# A7
try:
    x = 1
except ValueError:
    x = 2
print(x)
# my guess:  1
 
# A8
print(issubclass(KeyError, LookupError), issubclass(IndexError, LookupError), issubclass(ValueError, ArithmeticError), issubclass(ZeroDivisionError, ArithmeticError))
# my guess:  True   True  False True
 
# A9
try:
    1 / 0
except ZeroDivisionError as caught:
    pass
print("caught" in globals())
# my guess:  False
 
print("--- PART B: code it ---")
 
# B1. to_int(text, default=None): int(text), or default when the text is not a whole number (also when text is None).
def to_int(text, default=None):
    try:
        return int(text)
    except (ValueError,TypeError):
        return default
assert to_int("42") == 42 and to_int(" 7 ") == 7 and to_int("7.0") is None and to_int("") is None and to_int(None, -1) == -1 and to_int("x", 0) == 0
 
# B2. safe_get(seq, i, default=None): seq[i], or default when i is out of range (negative indexes are fine).
def safe_get(seq, i, default=None):
    try:
        return seq[i]
    except IndexError:
        return default
assert safe_get([1, 2], 5, "x") == "x" and safe_get([], 0) is None and safe_get([1, 2], -1) == 2 and safe_get("abc", 1) == "b"
 
# B3. safe_div(a, b): (True, a / b) or (False, None) when the division is impossible (zero divisor or wrong types).
def safe_div(a, b):
    try:
        return (True,a/b)
    except (ZeroDivisionError,TypeError):
        return False,None
assert safe_div(1, 4) == (True, 0.25) and safe_div(1, 0) == (False, None) and safe_div("a", 2) == (False, None) and safe_div(0, 5) == (True, 0.0)
 
# B4. parse_numbers(tokens): (floats of the valid tokens, list of the bad tokens in order). Catch the error per token.
def parse_numbers(tokens):
    valid=[]
    bad=[]
    for token in tokens:
        try:
            valid.append(float(token))
        except (TypeError,ValueError):
            bad.append(token)
    return valid,bad
assert parse_numbers(["1", "x", "2.5", ""]) == ([1.0, 2.5], ["x", ""]) and parse_numbers([]) == ([], [])
 
# B5. get_nested(data, *keys, default=None): follow keys/indexes through nested dicts and lists; any missing key, bad index or
#     wrong type on the way gives default.
def get_nested(data, *keys, default=None):
    curr = data
    try:
        for key in keys:
            curr = curr[key]
        return curr 
    except(TypeError,IndexError,KeyError):
        return default
cfg = {"a": {"b": [10, 20]}, "n": None}
assert get_nested(cfg, "a", "b", 1) == 20 and get_nested(cfg, "a", "x", default="d") == "d" and get_nested(cfg, "a", "b", 5) is None
assert get_nested(cfg, "n", "k", default=0) == 0 and get_nested(cfg) == cfg and get_nested(None, "a") is None
 
# B6. first_valid(values, parse): the first parse(v) that does not fail with ValueError, or None if all fail.
def first_valid(values, parse):
    for value in values:
        try:
            return parse(value)
        except ValueError:
            pass
    return None

assert first_valid(["x", "y", "7", "8"], int) == 7 and first_valid(["x"], int) is None and first_valid([], int) is None and first_valid(["0"], int) == 0
 
# B7. ratio(a, b): a / b, but 0.0 when b is zero. ONLY the ZeroDivisionError may be handled - a TypeError must still escape.
def ratio(a, b):
    try:
        return a/b
    except ZeroDivisionError:
        return 0.0
assert ratio(1, 4) == 0.25 and ratio(1, 0) == 0.0
escaped = False
try:
    ratio("x", 1)
except TypeError:
    escaped = True
assert escaped
 
# B8. count_outcomes(callables): call each zero-argument function; return (how many returned normally, how many raised any Exception).
def count_outcomes(callables):
    good=bad=0
    for callable in callables:
        try:
            callable()
            good+=1
        except Exception:
            bad+=1
    return good,bad
assert count_outcomes([lambda: 1, lambda: 1 / 0, lambda: [][0], lambda: None]) == (2, 2) and count_outcomes([]) == (0, 0)
 
# B9. retry(func, attempts): call func() up to `attempts` times; return the first result that does not raise ValueError, else None.
#     attempts <= 0 makes no calls.
calls = []
 
def flaky():
    calls.append(1)
    if len(calls) < 3:
        raise ValueError("not yet")
    return "ok"
 
def retry(func, attempts):
    for i in range(attempts):
        try:
            return func()
        except ValueError:
            pass
assert retry(flaky, 5) == "ok" and len(calls) == 3
calls.clear()
assert retry(flaky, 2) is None and len(calls) == 2 and retry(flaky, 0) is None and len(calls) == 2
 
# B10. exception_name(func): the NAME of the exception func() raises (e.g. "KeyError"), or None if it raises nothing.
def exception_name(func):
    try:
        func()
    except Exception as e:
        return type(e).__name__
    else:
        return None
assert exception_name(lambda: {}["k"]) == "KeyError" and exception_name(lambda: int("x")) == "ValueError" and exception_name(lambda: 1) is None
assert exception_name(lambda: 1 / 0) == "ZeroDivisionError"
 
print("--- PART C: explain in your own words ---")
# C1. Why catch a specific exception instead of `except:` or `except Exception:`? What does a bare except hide?
# my answer:  need to assign temp e for exception to analyse
# C2. Why does the order of except clauses matter (A5), and how does the exception hierarchy help (A8)?
# my answer: Exception is the base class need to catch specific exception need to catch before base exception  [ speific class,subclass,baseclass(Exception) ]
# C3. What should go inside a try block, and what is "EAFP" versus "LBYL" (check first)?
# my answer: dont know  "EAFP" versus "LBYL" 
print("ALL CHECKS PASSED")





# ======================================================================
# else, finally, raise   [Phase 13 - Errors and files]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: long runs must clean up (close files, release resources) even when something fails, report clearly which
# record failed, and never swallow an error they cannot handle. finally, raise and custom exceptions are how that is done.
print("--- PART A: predict the output ---")
 
# A1
try:
    x = 1
except ValueError:
    print("except")
else:
    print("else")
finally:
    print("finally")
# my guess:  else  finally
 
# A2
def f():
    try:
        return "try"
    finally:
        print("cleanup")
 
print(f())
# my guess:  cleanup  try
 
# A3
try:
    raise ValueError("boom")
except ValueError as err:
    print(err, repr(err), err.args)
# my guess: boom  ValueError(boom)  (boom,)
 
# A4
try:
    try:
        int("x")
    except ValueError as original:
        raise RuntimeError("wrapped") from original
except RuntimeError as wrapped:
    print(wrapped, type(wrapped.__cause__).__name__)
# my guess: wrapped  ValueError
 
# A5
for i in range(2):
    try:
        continue
    finally:
        print("f", i)
# my guess: f 0  f 1
 
# A6
try:
    try:
        1 / 0
    except ZeroDivisionError:
        print("log")
        raise
except ZeroDivisionError:
    print("outer")
# my guess: log outer
 
# A7
def g():
    x = 1
    try:
        return x
    finally:
        x = 2
 
print(g())
# my guess: 1 
 
# A8
class MyErr(Exception):
    pass
 
try:
    raise MyErr("x")
except Exception as err:
    print(type(err).__name__, isinstance(err, MyErr), str(err) , err)
# my guess: MyErr  True  x  x
 
# A9
try:
    assert 1 == 2, "nope"
except AssertionError as err:
    print(err)
# my guess: nope
 
print("--- PART B: code it ---")
 
# B1. parse_age(text): the int age. Raise ValueError("age must be 0..150") when it is outside 0..150
#     (text that is not a number raises the usual ValueError from int()).
def parse_age(text):
    age = int(text)
    if not (0 <= age <= 150):
        raise ValueError("age must be 0..150")
    return age

assert parse_age("30") == 30 and parse_age("0") == 0 and parse_age("150") == 150
messages = []
for bad in ["200", "-1", "abc"]:
    try:
        parse_age(bad)
    except ValueError as err:
        messages.append(str(err))
assert messages[:2] == ["age must be 0..150", "age must be 0..150"] and len(messages) == 3
 
# B2. class ConfigError(Exception) and require(config, key): the value, or raise ConfigError("missing: <key>").
class ConfigError(Exception):
    pass

def require(config, key): 
    try:
        return config[key]
    except KeyError:
        raise ConfigError(f"missing: {key}")
assert require({"a": 1}, "a") == 1 and require({"a": None}, "a") is None
try:
    require({}, "x")
    raised = None
except ConfigError as err:
    raised = err
assert str(raised) == "missing: x" and isinstance(raised, Exception)
 
# B3. process_all(items, handler): call handler(item) for every item. handler may raise ValueError. Return
#     {"ok": [results], "failed": [(item, message)], "attempts": number of items tried}. Count attempts in a finally clause.
def process_all(items, handler):
    result = {"ok": [], "failed": [], "attempts": 0}
    for item in items:
        try:
            res = handler(item)
        except ValueError as ve:
            result["failed"].append((item, str(ve)))
        else:
            result["ok"].append(res)
        finally:
            result["attempts"] += 1
    return result

def handler(x):
    if x < 0:
        raise ValueError("negative")
    return x * 2
 
assert process_all([1, -1, 2], handler) == {"ok": [2, 4], "failed": [(-1, "negative")], "attempts": 3}
assert process_all([], handler) == {"ok": [], "failed": [], "attempts": 0}
 
# B4. use_resource(log, fail): append "open" to log, then either raise RuntimeError("boom") (when fail is True) or return "done";
#     "close" must be appended to log in EVERY case.
def use_resource(log, fail):
    try:
        log.append("open")
        if fail:
            raise RuntimeError("boom")
        return "done"
    finally:
        log.append("close")
log = []
assert use_resource(log, False) == "done" and log == ["open", "close"]
log.clear()
try:
    use_resource(log, True)
    survived = True
except RuntimeError:
    survived = False
assert survived is False and log == ["open", "close"]
 
# B5. wrap_error(func): return func(); if it raises KeyError, raise ConfigError("lookup failed") FROM that KeyError.
#     Other exceptions must pass through unchanged.
def wrap_error(func):
    try:
        return func()
    except KeyError as ke:
        raise ConfigError("lookup failed") from ke


assert wrap_error(lambda: {"a": 1}["a"]) == 1
try:
    wrap_error(lambda: {}["k"])
    caught = None
except ConfigError as err:
    caught = err
assert str(caught) == "lookup failed" and isinstance(caught.__cause__, KeyError)
try:
    wrap_error(lambda: int("x"))
    other = None
except ValueError as err:
    other = err
assert other is not None
 
# B6. validate_all(rows): collect EVERY problem instead of stopping at the first. A row must have exactly 3 items ("need 3 fields")
#     and a non-empty first item ("empty name"), checked in that order. Return a list of (row index, message).
def validate_all(rows):
    result_toret=[]
    for i,row in enumerate(rows):
        if len(row) < 3:
            result_toret.append((i,"need 3 fields"))
        if not bool(row[0]):
            result_toret.append((i,"empty name"))
    return result_toret
assert validate_all([["a", 1, 2], ["b"], ["", 1, 2], ["c", 3, 4]]) == [(1, "need 3 fields"), (2, "empty name")] and validate_all([]) == []
 
# B7. logged_call(func, log): return func(); if it raises, append "error: <TypeName>" to log and RE-RAISE the same exception.
def logged_call(func, log):
    try:
        return func()
    except Exception as e:
        log.append(f"error: {type(e).__name__}")
        raise
log = []
boom = KeyError("k")
 
def fail():
    raise boom
 
try:
    logged_call(fail, log)
    same = None
except KeyError as caught:
    same = caught is boom
assert same is True and log == ["error: KeyError"] and logged_call(lambda: 5, log) == 5
 
# B8. safe_close_all(resources): call .close() on EVERY resource even if some raise OSError. Return the list of error messages.
class Door:
    def __init__(self, name, fail=False):
        self.name, self.fail, self.closed = name, fail, False
 
    def close(self):
        if self.fail:
            raise OSError("stuck " + self.name)
        self.closed = True
 
def safe_close_all(resources):
    err_list=[]
    for ins in resources:
        try:
            ins.close()
        except OSError as oe:
            err_list.append(str(oe))
    return err_list
da, db, dc = Door("a"), Door("b", True), Door("c")
assert safe_close_all([da, db, dc]) == ["stuck b"] and da.closed and dc.closed and not db.closed and safe_close_all([]) == []
 
# B9. mean_checked(values): the mean, using an `assert` to insist that values is not empty (message "values must not be empty").
def  mean_checked(values):
    assert values , "values must not be empty"
    return  sum(values)/len(values) 
assert mean_checked([1, 3]) == 2.0
try:
    mean_checked([])
    msg = None
except AssertionError as err:
    msg = str(err)
assert msg == "values must not be empty"
 
print("--- PART C: explain in your own words ---")
# C1. In what order do try, except, else and finally run, and when does `else` run (A1)?
# my answer:  try runs if it success run else run if rais eexcp except runs finally runs eveyrtime regardless of anything for each try block
# C2. Bare `raise`, `raise X`, and `raise X from y`: what does each do (A4, A6, B5, B7)?
# my answer: bare raise pass re-raise same exp  raise X create new isntance exp X , raise X from Y cuas eis y raising x excp
# C3. When should you raise an exception instead of returning None, and when is a custom exception class worth it?
# my answer: when there is condition should nt even run raise exp , busines logic check with cx formatted exp string to narrow down issue
# C4. Why are asserts only for "this can never happen" checks?
# my answer: single line output checker
print("ALL CHECKS PASSED")



# ======================================================================
# File handling: reading   [Phase 13 - Errors and files]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: raw data, logs and configs all live in files, often too big to load at once. Reading line by line, handling
# empty files, newlines, blank lines and encodings correctly is basic daily work.
import pathlib
import tempfile
from collections import deque
from itertools import islice
 
TMP = pathlib.Path(tempfile.mkdtemp())
(TMP / "a.txt").write_text("one\ntwo\n\nfour", encoding="utf-8")
(TMP / "empty.txt").write_text("", encoding="utf-8")
(TMP / "nums.txt").write_text("3\n1\n2\n", encoding="utf-8")
(TMP / "uni.txt").write_text("café\n", encoding="utf-8")
 
print("--- PART A: predict the output ---")
 
# A1
with open(TMP / "a.txt", encoding="utf-8") as f:
    print(repr(f.read()))
# my guess:  'one\ntwo\n\nfour'
 
# A2
with open(TMP / "a.txt", encoding="utf-8") as f:
    print([f.readline() for _ in range(4)], repr(f.readline()))
# my guess:   ['one\n', 'two\n', '\n' ,'four']  ''
 
# A3
with open(TMP / "a.txt", encoding="utf-8") as f:
    lines = f.readlines()
print(lines, len(lines))
# my guess: ['one\n' , 'two\n' , '\n' , '4' ]  4
 
# A4
text = (TMP / "nums.txt").read_text(encoding="utf-8")
print(text.splitlines(), text.split("\n"))
# my guess:  ['3', '1', '2']  ['3', '1', '2', '']
 
# A5
with open(TMP / "nums.txt", encoding="utf-8") as f:
    first = f.readline().strip()
    rest = f.read()
print(repr(first), repr(rest))
# my guess:  3     1\n2\n
 
# A6
with open(TMP / "a.txt", encoding="utf-8") as f:
    f.read(3)
    print(f.tell())
    f.seek(0)
    print(f.read(3))
# my guess:  3  one
 
# A7
with open(TMP / "empty.txt", encoding="utf-8") as f:
    print(repr(f.read()))
with open(TMP / "empty.txt", encoding="utf-8") as f:
    print(list(f))
# my guess:  ""    []
 
# A8
with open(TMP / "uni.txt", encoding="utf-8") as f:
    content = f.read()
print(len("café"), len("café".encode("utf-8")), repr(content))
# my guess:  4  5  café\n
 
# A9
with open(TMP / "nums.txt", encoding="utf-8") as f:
    data = [int(line) for line in f]
    print(data, f.closed)
print(f.closed)
# my guess:  [3,1,2]  False  True
 
print("--- PART B: code it ---")
 
# B1. read_lines(path): the lines WITHOUT line-ending characters, blank lines kept; an empty file gives [].
def read_lines(path):
    with open(path,"r",encoding="utf-8") as f:
        return [line.rstrip("\r\n") for line in f]
assert read_lines(TMP / "a.txt") == ["one", "two", "", "four"] and read_lines(TMP / "empty.txt") == [] and read_lines(TMP / "nums.txt") == ["3", "1", "2"]
 
# B2. count_stats(path): (number of lines, number of words, number of characters) reading the file line by line (not all at once).
def count_stats(path):
    lines = 0
    words = 0
    characters = 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            lines += 1
            words += len(line.split())
            characters += len(line)
    return lines, words, characters

assert count_stats(TMP / "empty.txt") == (0, 0, 0) and count_stats(TMP / "a.txt") == (4, 3, 13) and count_stats(TMP / "nums.txt") == (3, 3, 6)
 
# B3. read_numbers(path): the integers in the file, one per line; blank lines (even spaces only) are skipped.
(TMP / "gaps.txt").write_text("5\n\n  7 \n-2\n   \n", encoding="utf-8")
def read_numbers(path):
    with open(path, encoding="utf-8") as f:
        return [int(line) for line in f if line.strip()]

assert read_numbers(TMP / "gaps.txt") == [5, 7, -2] and read_numbers(TMP / "empty.txt") == [] and read_numbers(TMP / "nums.txt") == [3, 1, 2]
 
# B4. first_n_lines(path, n): the first n lines (without newline characters), reading only what is needed. n <= 0 -> [].
from itertools import islice

def first_n_lines(path, n):
    if n <= 0:
        return []
    with open(path, encoding="utf-8") as f:
        return [line.rstrip("\r\n") for line in islice(f, n)]

assert first_n_lines(TMP / "a.txt", 2) == ["one", "two"] and first_n_lines(TMP / "a.txt", 99) == ["one", "two", "", "four"]
assert first_n_lines(TMP / "a.txt", 0) == [] and first_n_lines(TMP / "a.txt", -1) == [] and first_n_lines(TMP / "empty.txt", 3) == []
 
# B5. read_table(path): first line = comma-separated header; every other line becomes a dict header -> value (strings, spaces stripped).
#     Blank lines and rows with the wrong number of fields are skipped.
(TMP / "t.csv").write_text("name,age\nAnn,30\n\nBob , 25\nbad\nCy,41\n", encoding="utf-8")
(TMP / "h.csv").write_text("a,b\n", encoding="utf-8")
def read_table(path):
    with open(path, encoding="utf-8") as f:
        header_line = f.readline()
        if not header_line:
            return []
        headers = [h.strip() for h in header_line.split(",")]
        
        rows = []
        for line in f:
            if not line.strip():
                continue
            fields = [field.strip() for field in line.split(",")]
            if len(fields) == len(headers):
                rows.append(dict(zip(headers, fields)))
        return rows

assert  read_table(TMP / "t.csv") == [{"name": "Ann", "age": "30"}, {"name": "Bob", "age": "25"}, {"name": "Cy", "age": "41"}] and read_table(TMP / "h.csv") == []


# B6. read_chunks(path, size): GENERATOR of successive pieces of at most `size` characters until the end. size <= 0 yields nothing.
def read_chunks(path, size):
    if size <= 0:
        return
    with open(path, encoding="utf-8") as f:
        while True:
            chunk = f.read(size)
            if not chunk:
                break
            yield chunk

assert list(read_chunks(TMP / "a.txt", 4)) == ["one\n", "two\n", "\nfou", "r"] and list(read_chunks(TMP / "empty.txt", 4)) == [] and list(read_chunks(TMP / "a.txt", 0)) == []
assert "".join(read_chunks(TMP / "a.txt", 5)) == "one\ntwo\n\nfour"
 
# B7. tail(path, n): the last n lines without newline characters (use deque(maxlen=n)); n <= 0 -> [].
from collections import deque
def tail(path, n):
    if n<=0:
        return []
    with open(path,"r",encoding="utf-8") as f:
        last_n =list(deque(f,maxlen=n))
    return [line.rstrip("\n\r") for line in last_n]
assert tail(TMP / "a.txt", 2) == ["", "four"] and tail(TMP / "a.txt", 10) == ["one", "two", "", "four"] and tail(TMP / "a.txt", 0) == [] and tail(TMP / "empty.txt", 2) == []
 
# B8. file_state(path): "missing" if there is no such file, "empty" if it has size 0, otherwise "has data". (pathlib)
import pathlib

def file_state(path):
    p = pathlib.Path(path)
    if not p.is_file():
        return "missing"
    if p.stat().st_size == 0:
        return "empty"
    return "has data"

assert file_state(TMP / "nope.txt") == "missing" and file_state(TMP / "empty.txt") == "empty" and file_state(TMP / "a.txt") == "has data"
 
# B9. word_frequencies(path): dict lowercase word -> count; the characters . , ! ? ; : are stripped from both ends of each word.
(TMP / "w.txt").write_text("The cat. The dog!\nA cat,\n", encoding="utf-8")
def word_frequencies(path):
    counts = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            for token in line.lower().split():
                word = token.strip(".,!?;:")
                if word:
                    counts[word] = counts.get(word, 0) + 1
    return counts


assert word_frequencies(TMP / "w.txt") == {"the": 2, "cat": 2, "dog": 1, "a": 1} and word_frequencies(TMP / "empty.txt") == {}
 
# B10. read_text_safe(path, default=""): the file's text, or default when the file does not exist.
def read_text_safe(path, default=""):
    p = pathlib.Path(path)
    if not p.is_file():
        return default
    else:
        return pathlib.Path(p).read_text(encoding="utf-8")
assert read_text_safe(TMP / "a.txt") == "one\ntwo\n\nfour" and read_text_safe(TMP / "nope.txt") == "" and read_text_safe(TMP / "nope.txt", "x") == "x"
assert read_text_safe(TMP / "empty.txt", "x") == ""
 
print("--- PART C: explain in your own words ---")
# C1. read() vs readline() vs readlines() vs `for line in f`: which one is memory-safe for a huge file, and why?
# my answer:  get whole content into string  reads line by line  return lines as list almost == readline()  last chunk line by line reading si memroy isntead of whole content into ram
# C2. Why strip newlines, why splitlines() instead of split("\n") (A4), and why always pass encoding="utf-8" (A8)?
# my answer: strips remove trailing and fornt empty spaces , handled of remove trailing \n where as split give extra '' as text
# C3. What do tell() and seek() do, and what does reading an empty file give (A6, A7)?
# my answer: after read or anytine tell tells in which of character its index points to seek reset given index to input , "" []
print("ALL CHECKS PASSED")





# ======================================================================
# File handling: writing and appending   [Phase 13 - Errors and files]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: results, logs and checkpoints are written to disk. The difference between "w" (erases!) and "a",
# forgetting to close, and half-written files after a crash are real ways to lose a day of work.
import json
import os
import pathlib 
import tempfile
 
TMP49 = pathlib.Path(tempfile.mkdtemp())
p = TMP49 / "x.txt"
 
print("--- PART A: predict the output ---")
 
# A1
with open(p, "w", encoding="utf-8") as f:
    n = f.write("hi\n")
print(n)
with open(p, "w", encoding="utf-8") as f:
    f.write("yo")
print(repr(p.read_text(encoding="utf-8")))
# my guess:3  "yo"
 
# A2
with open(p, "a", encoding="utf-8") as f:
    f.write("!")
print(repr(p.read_text(encoding="utf-8")))
# my guess:  'yo!'
 
# A3
with open(p, "w", encoding="utf-8") as f:
    f.writelines(["a", "b\n", "c"])
print(repr(p.read_text(encoding="utf-8")))
# my guess:  'ab\nc'
 
# A4
with open(p, "w", encoding="utf-8") as f:
    print("x", "y", file=f)
    print(1, file=f)
print(repr(p.read_text(encoding="utf-8")))
# my guess:  'x y\n1\n'
 
# A5
try:
    open(p, "x")
except FileExistsError:
    print("exists")
# my guess: exists
 
# A6
with open(p, "w", encoding="utf-8") as f:
    print(f.write("é"))
print(p.stat().st_size)
# my guess: 1  2
 
# A7
f = open(p, "w", encoding="utf-8")
f.write("data")
print(repr(p.read_text(encoding="utf-8")))
f.close()
print(repr(p.read_text(encoding="utf-8")))
# my guess: ''  'data'
 
# A8
print(json.dumps({"a": [1, 2], "b": None, "c": True}))
print(json.loads('{"x": 1}'), json.loads('[1, 2.0, "a"]'))
# my guess:  {"a": [1, 2], "b": null, "c": true}  {'x': 1} [1, 2.0, 'a']
 
# A9
print(p.write_text("abc"), p.read_text(), p.read_bytes())
# my guess: 3  abc  b'abc'
 
print("--- PART B: code it ---")
 
# B1. save_lines(path, lines): write each line followed by "\n", replacing the old content. Return the number of lines.
#     An empty list leaves an empty file.
def save_lines(path, lines):
    count=0
    with open(path,"w",encoding="utf-8") as f:
        for line in lines:
            f.write(line+"\n")
            count+=1
    return count
q = TMP49 / "lines.txt"
assert save_lines(q, ["a", "b"]) == 2 and q.read_text(encoding="utf-8") == "a\nb\n"
assert save_lines(q, []) == 0 and q.read_text(encoding="utf-8") == ""
 
# B2. append_line(path, text): add text + "\n" at the END of the file (creating it if it does not exist).
def append_line(path, text):
    with open(path,"a",encoding="utf-8") as f:
        f.write(f"{text}\n")
r = TMP49 / "log.txt" 
append_line(r, "one")
append_line(r, "two")
assert r.read_text(encoding="utf-8") == "one\ntwo\n"
 
# B3. save_numbers(path, nums) writes one number per line using repr(); load_numbers(path) reads them back with the SAME types
#     (text containing ".", "e" or "E" -> float, otherwise int); blank lines are skipped.
def save_numbers(path, nums):
    with open(path, "w", encoding="utf-8") as f:
        for num in nums:
            f.write(f"{repr(num)}\n")

def load_numbers(path):
    result = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            token = line.strip()
            if not token:
                continue
            if any(ch in token for ch in (".", "e", "E")):
                result.append(float(token))
            else:
                result.append(int(token))
    return result


nums_path = TMP49 / "nums.txt"
data = [1, -2, 0.1, 3.5, 1e-07, 10]
save_numbers(nums_path, data)
back = load_numbers(nums_path)
assert back == data and [type(v) for v in back] == [type(v) for v in data]
save_numbers(nums_path, [])
assert load_numbers(nums_path) == []
 
# B4. roundtrip(obj, path): save obj as JSON to path, load it again, and return what comes back. (Note what JSON changes!)
def roundtrip(obj, path):
    with open(path,"w",encoding="utf-8") as f:
        f.write(json.dumps(obj))
    with open(path,"r",encoding="utf-8") as f:
        return json.loads(f.readline())
jp = TMP49 / "d.json"
assert roundtrip({"a": [1, None, True], "b": {"c": 2.5}}, jp) == {"a": [1, None, True], "b": {"c": 2.5}}
assert roundtrip({1: "a"}, jp) == {"1": "a"} and roundtrip((1, 2), jp) == [1, 2] and roundtrip({"t": (1, 2)}, jp) == {"t": [1, 2]}
 
# B5. write_rows(path, header, rows): write the header and then each row as comma-joined text (one line each). Return the number of rows.
def write_rows(path, header, rows):
    count = 0
    with open(path, "w", encoding="utf-8") as f:
        f.write(",".join(str(h) for h in header) + "\n")
        for row in rows:
            f.write(",".join(str(cell) for cell in row) + "\n")
            count += 1
    return count

rows_path = TMP49 / "rows.csv"
assert write_rows(rows_path, ["name", "age"], [["Ann", 30], ["Bob", 25]]) == 2
assert rows_path.read_text(encoding="utf-8").splitlines() == ["name,age", "Ann,30", "Bob,25"]
assert write_rows(rows_path, ["x"], []) == 0 and rows_path.read_text(encoding="utf-8") == "x\n"
 
# B6. copy_file(src, dst, upper=False): copy the text line by line (capitals if upper=True); return the number of lines copied.
def copy_file(src, dst, upper=False):
    count = 0
    with open(src, encoding="utf-8") as fin, open(dst, "w", encoding="utf-8") as fout:
        for line in fin:
            fout.write(line.upper() if upper else line)
            count += 1
    return count

src = TMP49 / "src.txt"
src.write_text("ab\ncd\n", encoding="utf-8")
dst = TMP49 / "dst.txt"
assert copy_file(src, dst) == 2 and dst.read_text(encoding="utf-8") == "ab\ncd\n" and copy_file(src, dst, upper=True) == 2 and dst.read_text(encoding="utf-8") == "AB\nCD\n"
empty_src = TMP49 / "empty_src.txt"
empty_src.write_text("", encoding="utf-8")
assert copy_file(empty_src, dst) == 0 and dst.read_text(encoding="utf-8") == "" and src.read_text(encoding="utf-8") == "ab\ncd\n"
 
# B7. log_event(path, level, message): append the line "<LEVEL>: <message>" (level in capitals) and a newline.
def log_event(path, level, message):
    with open(path,"a",encoding="utf-8") as f:
        print(f"{level.upper()}: {message}",file=f)
lp = TMP49 / "events.log"
log_event(lp, "info", "start")
log_event(lp, "Warn", "slow")
assert lp.read_text(encoding="utf-8") == "INFO: start\nWARN: slow\n"
 
# B8. safe_write(path, text): write text to path + ".tmp" first and then move it over path with os.replace, so a crash can never leave
#     a half-written path. No ".tmp" file may remain.
def safe_write(path, text):
    tmp_path = pathlib.Path(str(path) + ".tmp")
    try:
        with open(tmp_path, "w", encoding="utf-8") as f:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_path, path)
    except BaseException:
        tmp_path.unlink(missing_ok=True)
        raise


sp = TMP49 / "safe.txt"
sp.write_text("old", encoding="utf-8")
safe_write(sp, "new")
assert sp.read_text(encoding="utf-8") == "new" and not pathlib.Path(str(sp) + ".tmp").exists()
sp2 = TMP49 / "fresh.txt"
safe_write(sp2, "x")
assert sp2.read_text(encoding="utf-8") == "x"
 
# B9. ensure_dir_and_write(path, text): create any missing parent folders, write text, and return the path as a Path.
def ensure_dir_and_write(path, text):
    p = pathlib.Path(path)
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(text,encoding="utf-8")
    return p
deep = TMP49 / "a" / "b" / "c.txt"
out = ensure_dir_and_write(deep, "hi")
assert out == deep and deep.read_text(encoding="utf-8") == "hi" and ensure_dir_and_write(deep, "again").read_text(encoding="utf-8") == "again"
 
# B10. merge_files(paths, out_path): write the texts of the existing files one after another into out_path; make sure each file's text
#      ends with a newline; skip paths that do not exist. Return how many files were merged.
def merge_files(paths, out_path):
    count = 0
    with open(out_path, "w", encoding="utf-8") as fout:
        for path in paths:
            p = pathlib.Path(path)
            if p.is_file():
                content = p.read_text(encoding="utf-8")
                if content and not content.endswith("\n"):
                    content += "\n"
                fout.write(content)
                count += 1
    return count

f1, f2 = TMP49 / "m1.txt", TMP49 / "m2.txt"
f1.write_text("a\n", encoding="utf-8")
f2.write_text("b", encoding="utf-8")
mo = TMP49 / "merged.txt"
assert merge_files([f1, TMP49 / "missing.txt", f2], mo) == 2 and mo.read_text(encoding="utf-8") == "a\nb\n" and merge_files([], mo) == 0 and mo.read_text(encoding="utf-8") == ""
 
print("--- PART C: explain in your own words ---")
# C1. What do the modes "r", "w", "a", "x", "r+" do? Which one silently destroys existing data (A1)?
# my answer: r-read , w - creates if not wipes content  a-creates if not append alway last to file  x-creates if not present but through alreayd exisit if already exists not overwrite r+-read write not wipes but overwrites always start with pointer 0
# C2. Why can a file look empty before close() (A7), and what fixes it? Why is write() not adding newlines (A3)?
# my answer: before close data stay in pythons inmemory only it goes at close ,open with fix this .close automatically becuase we need to add mnaully \n
# C3. What does JSON change on a round trip (B4), and why write to a temp file and os.replace (B8)?
# my answer: json dump into string then stirngs into types , os replace temp file ith src when busness logic needds to repalce os provides feat for that so pyhton doe sit
print("ALL CHECKS PASSED")


"""


# ======================================================================
# Context managers: with   [Phase 13 - Errors and files]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: `with` guarantees cleanup - files closed, temporary settings restored, partial checkpoints discarded - even when
# the code inside fails. Writing your own context manager is how reliable experiment tooling is built.
import contextlib
import io
import os
import pathlib
import tempfile
from contextlib import ExitStack, contextmanager, suppress
 
TMP50 = pathlib.Path(tempfile.mkdtemp())
(TMP50 / "a.txt").write_text("first\n", encoding="utf-8")
(TMP50 / "b.txt").write_text("second\nmore\n", encoding="utf-8")
 
print("--- PART A: predict the output ---")
 
# A1
with open(TMP50 / "a.txt", encoding="utf-8") as f:
    pass
print(f.closed)
# my guess: True
 
# A2
class Ctx:
    def __enter__(self):
        print("enter")
        return "val"
 
    def __exit__(self, exc_type, exc, tb):
        print("exit", exc_type is None)
        return False
 
with Ctx() as v:
    print("body", v)
# my guess: enter  ->  body val  ->  exit True
 
# A3
try:
    with Ctx():
        raise ValueError
except ValueError:
    print("caught")
# my guess:  enter -> exit False -> caught 
 
# A4
class Quiet:
    def __enter__(self):
        return self
 
    def __exit__(self, *exc):
        return True
 
with Quiet():
    1 / 0
print("after")
# my guess:  after
 
# A5
@contextmanager
def tag(name):
    print("<" + name + ">")
    yield
    print("</" + name + ">")
 
with tag("b"):
    print("text")
# my guess: <b> text </b>
 
# A6
with open(TMP50 / "a.txt", encoding="utf-8") as f1, open(TMP50 / "b.txt", encoding="utf-8") as f2:
    print(f1.closed, f2.closed)
print(f1.closed, f2.closed)
# my guess:  False ,False   True,True
 
# A7
with suppress(KeyError):
    {}["k"]
print("ok")
# my guess: ok
 
# A8
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    print("hidden")
print(repr(buf.getvalue()))
# my guess:  'hidden\n'
 
# A9
class Named:
    def __init__(self, n):
        self.n = n
 
    def __enter__(self):
        print("enter", self.n)
        return self
 
    def __exit__(self, *exc):
        print("exit", self.n)
        return False
 
with Named(1), Named(2):
    print("body")
# my guess: enter 1  enter 2 body  exit 2 exit 1
 
print("--- PART B: code it ---")
 
# B1. class Indent: a context manager that raises the module-level indent level by one on entry and lowers it again on exit
#     (even when the body fails). say(msg) (given) prints msg indented by two spaces per level.
def say(msg):
    print("  " * Indent.level + msg)
 
class Indent:
    level = 0

    def __enter__(self):
        Indent.level += 1
        return self

    def __exit__(self, *exc):
        Indent.level -= 1
        return False

buffer = io.StringIO()
with contextlib.redirect_stdout(buffer):
    with Indent():
        say("a")
        with Indent():
            say("b")
        say("c")
    say("d")
assert buffer.getvalue() == "  a\n    b\n  c\nd\n" and Indent.level == 0
try:
    with Indent():
        raise ValueError
except ValueError:
    pass
assert Indent.level == 0
 
# B2. opened_log(log, name): a @contextmanager that appends "open <name>" on entry and ALWAYS "close <name>" on exit; it yields name.
@contextmanager
def opened_log(log, name):
    log.append(f"open {name}")
    try:
         yield name
    finally:
         log.append(f"close {name}")

log = []
with opened_log(log, "a") as who:
    assert who == "a"
try:
    with opened_log(log, "b"):
        raise ValueError
except ValueError:
    pass
assert log == ["open a", "close a", "open b", "close b"]
 
# B3. class ignore(*exc_types): a context manager that swallows exceptions of the given types and lets every other exception through.
class ignore:
    def __init__(self, *exc_types):
        self.exp = exc_types

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        if exc_type is not None and issubclass(exc_type, self.exp):
            return True
        return False



with ignore(ValueError):
    int("x")
with ignore():
    pass
survived = True
try:
    with ignore(KeyError):
        raise ValueError("no")
    survived = True
except ValueError:
    survived = False
assert survived is False
with ignore(KeyError, IndexError):
    [][1]
 
# B4. temporary_value(d, key, value): a @contextmanager that sets d[key] = value inside the block and afterwards restores the old
#     value (or removes the key if it did not exist) - even when the block fails.
@contextmanager
def temporary_value(d, key, value):
    had_key = key in d
    old_val = d.get(key)
    d[key] = value
    try:
        yield d
    finally:
        if had_key:
            d[key] = old_val
        else:
            del d[key]
settings = {"lr": 0.1}
with temporary_value(settings, "lr", 0.5) as s:
    assert s["lr"] == 0.5
assert settings == {"lr": 0.1}
with temporary_value(settings, "new", 1):
    assert settings["new"] == 1
assert settings == {"lr": 0.1}
try:
    with temporary_value(settings, "lr", 9):
        raise RuntimeError
except RuntimeError:
    pass
assert settings == {"lr": 0.1}
 
# B5. working_directory(path): a @contextmanager that changes the current directory (os.chdir) inside the block and goes back afterwards.
@contextmanager
def working_directory(path):
    temp=os.getcwd()
    p=pathlib.Path(path)
    os.chdir(p)
    try:
        yield
    finally:
        os.chdir(temp)
start = os.getcwd()
with working_directory(TMP50):
    assert os.path.samefile(os.getcwd(), TMP50)
assert os.getcwd() == start
 
# B6. atomic_writer(path): a @contextmanager yielding a file open for writing. Inside, data goes to path + ".tmp".
#     If the block succeeds, the temp file REPLACES path (os.replace). If it fails, the temp file is removed, path is untouched,
#     and the error still propagates.
@contextmanager
def atomic_writer(path):
    tmp_path = str(path) + ".tmp"
    try:
        with open(tmp_path, "w", encoding="utf-8") as f:
            yield f
        # Only runs if the 'with' body succeeded without raising an exception:
        os.replace(tmp_path, path)
    except BaseException:
        # Clean up the temp file if anything failed, then re-raise the original error
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
        raise

target = TMP50 / "ckpt.txt"
target.write_text("old", encoding="utf-8")
with atomic_writer(target) as f:
    f.write("new")
assert target.read_text(encoding="utf-8") == "new" and not pathlib.Path(str(target) + ".tmp").exists()
try:
    with atomic_writer(target) as f:
        f.write("half")
        raise ValueError("crash")
except ValueError:
    pass
assert target.read_text(encoding="utf-8") == "new" and not pathlib.Path(str(target) + ".tmp").exists()
 
# B7. capture_output(): a @contextmanager yielding a StringIO that collects everything printed inside the block.
@contextmanager
def capture_output():
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        yield buf

with capture_output() as out:
    print("x")
    print("y", end="")
assert out.getvalue() == "x\ny"
 
# B8. read_two(a, b): (first line of file a, first line of file b), both without the newline, using ONE with statement. An empty file gives "".
def read_two(a, b):
    with open(a,"r",encoding="utf-8") as fone , open(b,"r",encoding="utf-8") as ftwo:
        return fone.readline().rstrip("\r\n"),ftwo.readline().rstrip("\n\r")
(TMP50 / "e.txt").write_text("", encoding="utf-8")
assert read_two(TMP50 / "a.txt", TMP50 / "b.txt") == ("first", "second") and read_two(TMP50 / "e.txt", TMP50 / "a.txt") == ("", "first")
 
# B9. enter_all(resources): enter EVERY resource as a context manager with contextlib.ExitStack and return how many were entered.
#     Whatever happens, every resource that was entered must be exited again. Resource (given) records its state in .closed.
from contextlib import ExitStack
class Resource:
    def __init__(self, name, fail_on_enter=False):
        self.name, self.fail_on_enter, self.closed = name, fail_on_enter, None
 
    def __enter__(self):
        if self.fail_on_enter:
            raise RuntimeError("cannot open " + self.name)
        self.closed = False
        return self
 
    def __exit__(self, *exc):
        self.closed = True
        return False

def enter_all(resources):
    with ExitStack() as stack:
        count = 0
        for r in resources:
            stack.enter_context(r)
            count += 1
        return count


r1, r2 = Resource("r1"), Resource("r2")
assert enter_all([r1, r2]) == 2 and r1.closed is True and r2.closed is True and enter_all([]) == 0
x1, x2, x3 = Resource("x1"), Resource("x2", fail_on_enter=True), Resource("x3")
try:
    enter_all([x1, x2, x3])
    failed = False
except RuntimeError:
    failed = True
assert failed and x1.closed is True and x2.closed is None and x3.closed is None
 
print("--- PART C: explain in your own words ---")
# C1. What exactly does `with X as v:` call, and in what order (A2, A3)? What do the three __exit__ arguments tell you?
# my answer: with call enter when X as v then with block runs thn exit method runs , nested with works like stack 
# C2. What does returning True from __exit__ do (A4, B3), and why is that dangerous if overused?
# my answer: return True means python after with block assumes we handled exception so it swallows and goes to next , exps wallowed when returning true
# C3. How does @contextmanager turn a generator into a context manager, and why is try/finally essential around the yield (B2, B4, B6)?
# my answer: generator has yield pause , so before yield is entry after yield is exit , try had finanly runs so assume finnaly is exit before try is entry in try has yield simulatinon
# C4. Name three research-code situations for context managers.
# my answer: donjt know
print("ALL CHECKS PASSED")
 