

"""

# Defining Function and calling them

def say_welcome():
    print("Welcome to Funtions Chapter")
say_welcome()

# Parameters and Arguments

def welcome_user(username):  # palceholder here is parmaters = username
    print(f" Hello {username}!")
welcome_user("AI Researcher")    # AI Researcher -> Arguments


# return in function

def calculate_square(number):
    return number * number
num = 3
square = calculate_square(num)
print(f" Square of {num} is {square}")


# Default Arguments

def order_coffee(size="Light"):
    print(f"Preparing a {size} cup of coffee")
order_coffee("Strong")
order_coffee()



# keywords ( explicitly name the parameter ) and positional arguments (matched parameters based on their order )

def animal_sound(animal,sound):
    print(f"Sound of {animal} is : {sound}")
animal_sound("Dog","Bow Bow")  # positional arguments
animal_sound(sound="Meow Meow",animal="Cat")  # keywords ( order does not matter )


# *args **kwargs - allow functions a flexible number of inputs

def log_data(*args,**kwargs):
    print("Positional items :" , args)  # gathers extra positional arguments into tuple
    print("Keyword pairs : ", kwargs)   # gathers extra keyword arguments into dictionary
log_data(10,20,30,city="Chennai",role="Admin")



# Scope ( where a variable can be accessed ) : Local and Global

app_name = "PyTorch"  # Global variable

def show_status():
    status ="Active"   # Local variable
    print(f"{app_name} is {status}")
show_status()
# print(status)   Error! status does not exists outside function



# lambda fucntion - small anonymous single line function used for quick operations

add_tax = lambda price: price * 1.18
print(add_tax(100))



# Built-In Functions - eg: map,sorted,filter ( often apir with lambda )

numbers = [5, 2, 9, 1, 8]

# map(): applies a function to every item
doubled = list(map(lambda x: x * 2, numbers))
print("Doubled:", doubled)  # Output: [10, 4, 18, 2, 16]

# filter(): keeps items that return True
evens = list(filter(lambda x: x % 2 == 0, numbers))
print("Evens:", evens)      # Output: [2, 8]

# sorted(): returns a new sorted list
ordered = sorted(numbers)
print("Sorted:", ordered)   # Output: [1, 2, 5, 8, 9]


# practise checkpoints

def generate_receipt(customer, *prices, discount=0, **details):
    subtotal = sum(prices)
    total = subtotal - (subtotal * discount / 100)
    
    print(f"--- Receipt for {customer} ---")
    for key, value in details.items():
        print(f"{key.capitalize()}: {value}")
    return f"Final Total: ₹{total:.2f}"

# Calling the combined function
summary = generate_receipt(
    "Karthik", 
    250, 150, 100, 
    discount=10, 
    payment="UPI", 
    branch="Main Street"
)
print(summary)
# Output:
# --- Receipt for Karthik ---
# Payment: UPI
# Branch: Main Street
# Final Total: ₹450.00


"""

import math
import copy

"""


# ======================================================================
# Defining functions and calling them   [Phase 9 - Functions]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: every experiment is a pipeline of small named steps. Functions are objects you can store,
# pass around and look up by name; getting return-vs-print and None right is the foundation of all research code.
import inspect
 
print("--- PART A: predict the output ---")
 
# A1
def greet():
    print("hi")
 
r = greet()
print(r)
# my guess: : hi None
 
# A2
def square(x):
    return x * x
 
table = {"sq": square, "neg": lambda x: -x}
print(table["sq"](4), table["neg"](4))
# my guess: 16 -4
 
# A3
def nothing():
    pass
 
print(nothing(), nothing.__name__, callable(nothing))
# my guess: None nothing True
 
# A4
def typed(x: int = 3) -> str:
    return x
 
print(typed("a"), typed.__annotations__)
# my guess: a {'x': <class 'int'>, 'return': <class 'str'>}
 
# A5
def a():
    return 1
 
b = a
 
def a():
    return 2
 
print(b(), a())
# my guess: 1 2
 
# A6
print(type(len).__name__, type(square).__name__, type(lambda: 0).__name__)
# my guess: len  square  lambda
 
# A7
def add_one(L):
    L.append(1)
 
data = []
add_one(data)
add_one(data)
print(data, add_one(data))
# my guess: [1,1,1] None
 
print("--- PART B: code it ---")
 
# B1. clamp(x, lo, hi): x limited to the range lo..hi (lo == hi is allowed; assume lo <= hi)
def clamp(x,l,h):
    if x <= l:
        return l
    elif x >= h:
        return h
    else:
        return x
assert clamp(5, 0, 10) == 5 and clamp(-1, 0, 10) == 0 and clamp(11, 0, 10) == 10
assert clamp(3, 3, 3) == 3 and clamp(0.5, 0, 1) == 0.5
 
# B2. mean(values): the average as a float. An EMPTY list gives None (never crash).
def mean(num_list):
    if(len(num_list) == 0):
        return None
    return sum(num_list)/len(num_list)
assert mean([1, 2, 3, 4]) == 2.5 and mean([5]) == 5.0 and mean([]) is None and mean([0, 0]) == 0.0
 
# B3. min_max_scale(values): rescale so the smallest value becomes 0.0 and the largest 1.0.
#     Edge cases: empty list -> [], all values equal -> all 0.0 (no division by zero).
def min_max_scale(lists):
    if not lists:
        return []
    elif ([lists[0]] * len(lists) == lists):
        return [0.0] * len(lists)
    else:
        return [ ((x - min(lists)) / (max(lists) - min(lists))) for x in lists ]
assert min_max_scale([2, 4, 6]) == [0.0, 0.5, 1.0]
assert min_max_scale([]) == [] and min_max_scale([3, 3]) == [0.0, 0.0] and min_max_scale([-1, 1]) == [0.0, 1.0]
 
# B4. summary(values): the tuple (count, smallest, largest, mean). Empty list -> (0, None, None, None).
def summary(lists):
    if not lists:
        return (0,None,None,None)
    else:
        return (len(lists),min(lists),max(lists),sum(lists)/len(lists))
assert summary([4, 8, 15]) == (3, 4, 15, 9.0) and summary([]) == (0, None, None, None) and summary([2]) == (1, 2, 2, 2.0)
 
# B5. variance(values): population variance (average squared distance from the mean), using your mean().
#     Empty -> None, one value -> 0.0.
def variance(lists):
    mean_val = mean(lists)
    if mean_val is None:
        return None
    return sum((x-mean_val)**2 for x in lists)/len(lists)
assert variance([2, 4, 4, 4, 5, 5, 7, 9]) == 4.0 and variance([3]) == 0.0 and variance([]) is None
 
# B6. Dispatch by name: apply_op(name, a, b) looks the function up in OPS; an unknown name gives None.
def add(a, b):
    return a + b
 
def mul(a, b):
    return a * b
 
OPS = {"add": add, "mul": mul}
def apply_op(name, a, b):
    func = OPS.get(name)
    if func is None:
        return None
    return func(a, b)
assert apply_op("add", 2, 3) == 5 and apply_op("mul", 2, 3) == 6 and apply_op("pow", 2, 3) is None
 
# B7. A documented, annotated function: hypotenuse(a, b) returns sqrt(a*a + b*b) as a float.
#     Annotate a: float, b: float, -> float and give it a docstring that starts with "Return".
def hypotenuse(a: float, b: float) -> float:
    \"""Return\"""
    return math.sqrt((a * a) + (b*b))
assert hypotenuse(3, 4) == 5.0 and hypotenuse.__doc__.startswith("Return")
assert hypotenuse.__annotations__["return"] is float and list(inspect.signature(hypotenuse).parameters) == ["a", "b"]
 
# B8. Functions are values: apply_all(funcs, x) returns [f(x) for each f in funcs], in order.
def apply_all(func,x):
    return [f(x) for f in func]
assert apply_all([abs, str, lambda v: v * 2], -3) == [3, "-3", -6] and apply_all([], 1) == []
 
# B9. RETURN, don't print: shout(text) returns the text in capitals followed by "!"; it must print nothing.
import contextlib
import io
 
def shout(string):
    return string.upper()+"!"
buffer = io.StringIO()
with contextlib.redirect_stdout(buffer):
    result = shout("hey")
assert result == "HEY!" and buffer.getvalue() == ""
 
print("--- PART C: explain in your own words ---")
# C1. What is the difference between print(x) and return x inside a function, and what does the caller get when a function has no return?
# my answer: print writes to stdout , return x value to caller , None
# C2. Functions are objects (A2, A5, B6, B8). Name two research-code situations where passing/storing a function is useful.
# my answer: ??
# C3. What does `if __name__ == "__main__":` protect, and why do researchers put it at the bottom of script files?
# my answer: dont know
print("ALL CHECKS PASSED")



# ======================================================================
# Parameters and arguments   [Phase 9 - Functions]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: data lists are passed to many functions. Python passes references, so a function that quietly
# changes its argument can corrupt data used by the rest of the experiment. You must know when you mutate and when you copy.
print("--- PART A: predict the output ---")
 
# A1
def f1(L):
    L.append(1)
 
a = []
f1(a)
print(a)
# my guess:[1]
 
# A2
def f2(L):
    L = L + [1]
 
a = []
f2(a)
print(a)
# my guess:[] 
 
# A3
def f3(L):
    L += [1]
 
a = []
f3(a)
print(a)
# my guess: [1]
 
# A4
def f4(n):
    n += 1
 
x = 5
f4(x)
print(x)
# my guess: 5
 
# A5
def f5(d):
    d["k"] = 1
    return d
 
a = {}
b = f5(a)
print(a is b, a)
# my guess: True {'k':1}
 
# A6
def f6(L):
    L[:] = []
 
a = [1, 2]
f6(a)
print(a)
# my guess: []
 
# A7
def swap(p, q):
    p, q = q, p
 
x, y = 1, 2
swap(x, y)
print(x, y)
# my guess: 1,2
 
print("--- PART B: code it ---")
 
# B1. with_item(items, x): return a NEW list with x added at the end. The original list must not change.
def with_item(orig,x):
    return orig + [x]
orig = [1, 2]
new = with_item(orig, 3)
assert new == [1, 2, 3] and orig == [1, 2] and new is not orig
 
# B2. scale_in_place(values, factor): multiply every item of the SAME list by factor and return None.
def scale_in_place(values,factor):
    values[:] = [val * factor for val in values]
vals = [1, 2, 3]
same = vals
result = scale_in_place(vals, 10)
assert vals == [10, 20, 30] and vals is same and result is None
 
# B3. apply_twice(func, x): func(func(x)).
def apply_twice(fun,num):
    return fun(fun(num))
def double(v):
    return v * 2
 
assert apply_twice(double, 3) == 12 and apply_twice(str.upper, "a") == "A" and apply_twice(lambda s: s + "!", "hi") == "hi!!"
 
# B4. positives(values) returns a NEW list of the values > 0.
#     keep_positives(values) changes the SAME list so only the values > 0 remain, and returns None.
def positives(nums):
    return [num for num in nums if num > 0]
def keep_positives(data):
    data[:] = positives(data)
data = [3, -1, 0, 5]
assert positives(data) == [3, 5] and data == [3, -1, 0, 5]
alias = data
assert keep_positives(data) is None and data == [3, 5] and data is alias
empty = []
keep_positives(empty)
assert empty == [] and positives([]) == []
 
# B5. tally(words, counts): add one to counts[word] for every word (new words start at 1), modifying the dict you were given,
#     and return that same dict.
def tally(word_list,count_dict):
    for item in word_list:
        count_dict[item] = count_dict.get(item,0)+1
    return count_dict
counts = {"a": 1}
res = tally(["a", "b", "a"], counts)
assert counts == {"a": 3, "b": 1} and res is counts
other = {}
assert tally([], other) == {} and other == {}
 
# B6. compose2(f, g, x) returns f(g(x)).
def compose2(f,g,x):
    return f(g(x))
assert compose2(str, abs, -4) == "4" and compose2(len, str.split, "a b c") == 3
 
# B7. dot(a, b): sum of a[i] * b[i]. If the lists have different lengths return None (two empty lists give 0).
def dot(l1,l2):
    if (not l1 and not l2):
        return 0
    elif (len(l1) != len(l2)):
        return None
    else:
        return sum(x*y for (x,y) in zip(l1,l2))
assert dot([1, 2, 3], [4, 5, 6]) == 32 and dot([], []) == 0 and dot([1], [1, 2]) is None
 
# B8. top_k(scores, k): the k biggest scores, biggest first (ties keep input order). k <= 0 -> [], k bigger than the
#     list -> all of them. The input list must not change.
import heapq
def top_k(nums,k):
    if (k <= 0) or (not nums):
        return []
    return heapq.nlargest(k,nums)
s = [5, 9, 1, 9]
assert top_k(s, 2) == [9, 9] and s == [5, 9, 1, 9]
assert top_k(s, 0) == [] and top_k(s, -3) == [] and top_k(s, 10) == [9, 9, 5, 1] and top_k([], 3) == []
 
# B9. safe_divide(a, b): a / b, or None when b is zero (0, 0.0 and -0.0 all count as zero).
def safe_divide(a,b):
    if(math.isclose(b,0)):
        return None
    return a/b
assert safe_divide(1, 4) == 0.25 and safe_divide(1, 0) is None and safe_divide(1, 0.0) is None and safe_divide(1, -0.0) is None
 
print("--- PART C: explain in your own words ---")
# C1. Python passes object references. Why does f1 change the caller's list but f2 does not (A1, A2)? What about f3?
# my answer:  
# C2. When should a function mutate its argument and when should it return a new object? How do you make that obvious?
# my answer: for varibles vlaues instead of mutables , mutbales only change inplace
# C3. Why can't swap(p, q) in A7 swap the caller's variables? How do you swap two list items from a function?
# my answer: becuase p,q are local variable , since pass by ref is default so swap(l1,l2): l1,l2-l2,l1 enough
print("ALL CHECKS PASSED")




# ======================================================================
# Return values   [Phase 9 - Functions]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: analysis functions return several numbers, sometimes nothing useful (empty data), and callers
# unpack or test the result. Inconsistent return types and falsy results (0, None, []) are a classic source of silent bugs.
print("--- PART A: predict the output ---")
 
# A1
def two():
    return 1, 2
 
r = two()
print(r, type(r).__name__)
# my guess: (1,2) tuple
 
# A2
def sign(x):
    if x > 0:
        return "pos"
 
print(sign(1), sign(-1))
# my guess: pos None
 
# A3
def first_two():
    for i in range(3):
        if i == 1:
            return i
    return -1
 
print(first_two())
# my guess: 1
 
# A4
def extremes(L):
    return min(L), max(L)
 
lo, hi = extremes([3, 1, 2])
print(lo, hi)
# my guess: 1,3
 
# A5
def bare():
    return
 
print(bare() is None)
# my guess: True
 
# A6
def gen():
    yield 1
 
print(type(gen()).__name__)
# my guess: generator
 
# A7
def first_even(L):
    for x in L:
        if x % 2 == 0:
            return x
 
print(first_even([1, 3]), first_even([0]), bool(first_even([0])))
# my guess: None  0 False
 
print("--- PART B: code it ---")
 
# B1. min_max(values) returns (smallest, largest); an empty list returns (None, None).
def min_max(lists):
    if not lists:
        return (None,None)
    return(min(lists),max(lists))
assert min_max([3, 1, 2]) == (1, 3) and min_max([]) == (None, None) and min_max([7]) == (7, 7)
 
# B2. split_even_odd(nums) returns two lists (evens, odds), each in input order. Negative numbers count too.
def split_even_odd(lists):
    even=[]
    odd=[]
    for i in lists:
        even.append(i) if i%2 == 0 else odd.append(i)
    return even, odd
assert split_even_odd([1, 2, 3, 4]) == ([2, 4], [1, 3]) and split_even_odd([]) == ([], []) and split_even_odd([-1, -2]) == ([-2], [-1])
 
# B3. find_index(items, predicate): position of the first item for which predicate(item) is True, or -1.
#     Items such as 0 or "" are legal, so do not test truthiness of the position.
def find_index(nums,fun):
    index = [idx for idx,val in enumerate(nums) if fun(val)]
    return index[0] if index else -1
assert find_index([5, 0, 8], lambda v: v == 0) == 1 and find_index([5, 8], lambda v: v > 100) == -1
assert find_index([], lambda v: True) == -1 and find_index(["a", "", "b"], lambda s: s == "") == 1
 
# B4. running_stats(values) returns a dict {"n": count, "mean": mean, "min": smallest, "max": largest}.
#     For an empty list return {"n": 0}.
def running_stats(nums):
    if not nums:
        return {"n":0}
    dict_to_ret={}
    dict_to_ret["n"]=len(nums)
    dict_to_ret["mean"]=sum(nums)/len(nums)
    dict_to_ret["min"]=min(nums)
    dict_to_ret["max"]=max(nums)
    return dict_to_ret
assert running_stats([2, 4]) == {"n": 2, "mean": 3.0, "min": 2, "max": 4} and running_stats([]) == {"n": 0}
 
# B5. parse_pair(text): "a=b" -> ("a", "b"). Split on the FIRST "=" only, strip spaces around both parts.
#     No "=" -> (text, None).
def parse_pair(text):
     idx = text.find("=")
     if idx == -1:
         return text, None
     return text[:idx].strip(), text[idx + 1:].strip()
assert parse_pair("a=b") == ("a", "b") and parse_pair("a = b = c") == ("a", "b = c")
assert parse_pair("novalue") == ("novalue", None) and parse_pair("k=") == ("k", "") and parse_pair("=v") == ("", "v")
 
# B6. chunks(seq, size): list of consecutive pieces of length size (the last may be shorter). size <= 0 -> [].
def chunks(num,k):
    result = []
    if (k<=0) or not num:
        return result
    for i in range(0,len(num),k):
        result.append(num[i:i+k])
    return result
assert chunks([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]] and chunks([], 3) == [] and chunks([1], 0) == [] and chunks("abcd", 2) == ["ab", "cd"]
 
# B7. floor_divmod(a, b): (a // b, a % b) but (None, None) when b is 0.
def floor_divmod(n1,n2):
    if(n2 == 0):
        return (None,None)
    return divmod(n1,n2)
assert floor_divmod(7, 2) == (3, 1) and floor_divmod(-7, 2) == (-4, 1) and floor_divmod(5, 0) == (None, None)
 
# B8. log_sum_exp(values): log(sum(exp(v))) computed safely by subtracting the maximum first (exp(1000) alone is too
#     big for a float). An empty list gives float("-inf").
import math
 
def log_sum_exp(items):
    if not items:
        return float("-inf")
    maximum = max(items)
    exps = [math.exp(x-maximum) for x in items]
    return maximum+math.log(sum(exps))
assert math.isclose(log_sum_exp([1000.0, 1001.0, 1002.0]), 1002.4076059644, rel_tol=1e-10)
assert math.isclose(log_sum_exp([-1000.0, -1001.0]), -999.6867383125, rel_tol=1e-10)
assert log_sum_exp([5.0]) == 5.0 and log_sum_exp([]) == float("-inf")
 
# B9. countdown(n): a GENERATOR function that yields n, n-1, ..., 1 (nothing for n <= 0).
def countdown(n):
    for i in range(n, 0, -1):
        yield i

 
# B10. show_and_double(x): print "value=<x>" and RETURN x * 2 (so the caller can use the result).
import contextlib
import io
 
def show_and_double(n):
    print(f"value={n}")
    return 2*n
buffer = io.StringIO()
with contextlib.redirect_stdout(buffer):
    result = show_and_double(3)
assert result == 6 and buffer.getvalue() == "value=3\n"
 
print("--- PART C: explain in your own words ---")
# C1. A function can "return several values". What does it really return, and how does the caller take it apart?
# my answer: when first return reaching statement cause fcntion end (i mena execution done ) only one reutnr vlaue is poisble even fun have n return with n vlaues first return vlaue goe to
# C2. Why is a function that returns a list in one branch and None in another dangerous? Give a safer rule (A2, B1).
# my answer: bare return returns nOne
# C3. Why is `if first_even(L):` wrong when 0 is a valid answer (A7)? What do you write instead?
# my answer: 
# C4. What does `yield` change about a function (A6, B9)?
# my answer: yield returns list with yield expression
print("ALL CHECKS PASSED")





# ======================================================================
# Default arguments   [Phase 9 - Functions]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: experiment functions are full of defaults (learning settings, window sizes, seeds). The mutable
# default argument bug silently shares state between runs and can make results depend on call order.
print("--- PART A: predict the output ---")
 
# A1
def f1(x, L=[]):
    L.append(x)
    return L
 
print(f1(1), f1(2))
# my guess: [1,2] [1,2]
 
# A2
def f2(x, L=None):
    if L is None:
        L = []
    L.append(x)
    return L
 
print(f2(1), f2(2))
# my guess: [1]  [2]  # only first time default value assignnext time L point assigned address
 
# A3
n = 10
 
def f3(a=n):
    return a
 
n = 20
print(f3())
# my guess:10
 
# A4
def f4(a, b=2, c=3):
    return a + b + c
 
print(f4(1), f4(1, 5), f4(1, c=10))
# my guess: 6  9  13
 
# A5
def f5(x, scale=1.0):
    return x * scale
 
print(f5(3), f5(3, 0), f5(3, scale=0))
# my guess: 3.0 0 0
 
# A6
def f6(a=[]):
    a.append(1)
 
f6()
f6()
print(f6.__defaults__)
# my guess: ([1,1],)
 
# A7
def bad(x, y=None):
    y = y or 10
    return y
 
def good(x, y=None):
    if y is None:
        y = 10
    return y
 
print(bad(1, 0), good(1, 0))
# my guess: 10 0
 
print("--- PART B: code it ---")
 
# B1. append_to(item, target=None): add item to target and return it. Each call WITHOUT target must start from a fresh list.
def append_to(item,target=None):
    if target is None:
        target=[]
    target.append(item)
    return target
assert append_to(1) == [1] and append_to(2) == [2]
existing = [0]
assert append_to(5, existing) is existing and existing == [0, 5]
 
# B2. make_config(lr=0.1, steps=100, name="run") returns a dict with those three keys.
def make_config(lr=0.1, steps=100, name="run"):
    return {"lr":lr,"steps":steps,"name":name}
assert make_config() == {"lr": 0.1, "steps": 100, "name": "run"}
assert make_config(steps=5) == {"lr": 0.1, "steps": 5, "name": "run"} and make_config(0.5, 7, "x") == {"lr": 0.5, "steps": 7, "name": "x"}
 
# B3. A deliberate use of a mutable default: cached_square(n, _cache={}) remembers results between calls.
#     Record every real computation in the list `computed` (provided).
computed = []
def cached_square(n, _cache={}):
    if n in _cache:
        return _cache[n]
    computed.append(n)
    _cache[n]=n*n
    return _cache[n]
assert cached_square(4) == 16 and cached_square(4) == 16 and cached_square(5) == 25 and computed == [4, 5]
assert 4 in cached_square.__defaults__[0]
 
# B4. clip(x, lo=0.0, hi=1.0): limit x to lo..hi.
def clip(x, lo=0.0, hi=1.0):
    if(x <= lo):
        return lo
    elif(x >= hi):
        return hi
    else:
        return x
assert clip(1.5) == 1.0 and clip(-3) == 0.0 and clip(0.25) == 0.25 and clip(5, hi=3) == 3 and clip(-5, lo=-2) == -2
 
# B5. moving_avg(values, window=3): list of averages of every full window. Fewer values than window -> [].
def moving_avg(values, window=3):
    result=[] 
    if len(values) < window:
        return result
    for i in range(0,len(values)-window+1):
        result.append(sum(values[i:i+window])/window)
    return result
assert moving_avg([1, 2, 3, 4]) == [2.0, 3.0] and moving_avg([1, 2]) == [] and moving_avg([1, 2, 3], window=1) == [1.0, 2.0, 3.0]
 
# B6. join_words(words, sep=" ", end=""): the words joined by sep, followed by end.
def join_words(words, sep=" ", end=""):
    if not words:
        return ""+end
    return sep.join(words)+end
assert join_words(["a", "b"]) == "a b" and join_words(["a", "b"], sep="-", end="!") == "a-b!" and join_words([]) == ""
 
# B7. get_setting(settings, key, default=None): the stored value, or default when the key is missing.
#     A stored 0 or None is a real value and must be returned as is.
def  get_setting(settings, key, default=None):
    if not settings and default is None:
        return None
    elif not settings:
        return default
    else:
        return settings[key]
assert get_setting({"a": 0}, "a", 5) == 0 and get_setting({"a": None}, "a", 5) is None
assert get_setting({}, "a", 5) == 5 and get_setting({}, "a") is None
 
# B8. parse_flag(value, default=False): "true", "1", "yes" -> True; "false", "0", "no" -> False (any capitals, spaces
#     around are ignored); anything else (including None) -> default.
def parse_flag(value, default=False):
    if not isinstance(value, str):
        return default
    cleaned = value.strip().lower()
    if cleaned in ("true", "1", "yes"):
        return True
    if cleaned in ("false", "0", "no"):
        return False
    return default
assert parse_flag(" YES ") is True and parse_flag("0") is False and parse_flag("maybe") is False
assert parse_flag(None, default=True) is True and parse_flag("maybe", True) is True and parse_flag("No", True) is False
 
print("--- PART C: explain in your own words ---")
# C1. When is a default value evaluated, and why does that make `def f(x, L=[])` dangerous (A1, A6)?
# my answer: default evalutaed only method xecution only one time method evalutaion , defualt set to [] sinc eit mutbale defualt is one timeassign so all chnaegs defualt foes to this list
# C2. What is the standard fix, and why `is None` rather than `if not L`?
# my answer: since None is immutbale so is safer eveyime calling func defualt is none
# C3. Why is `y = y or 10` a bug when 0 is allowed (A7)? And when is a mutable default actually useful (B3)?
# my answer: 0 or 10 first truth vlaue so 10 wins , mutbale defualt for whn func need record on defualt
print("ALL CHECKS PASSED")



# ======================================================================
# Keyword and positional arguments   [Phase 9 - Functions]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: experiment functions take many settings. Keyword-only options (flags, seeds, sizes) prevent
# mix-ups between look-alike numbers, and being able to pass settings as a dict is how configs reach code.
import random
 
print("--- PART A: predict the output ---")
 
# A1
def f1(a, b, c=0):
    return (a, b, c)
 
print(f1(1, 2), f1(b=2, a=1), f1(1, c=5, b=3))
# my guess: (1,2,0)  (1,2,0) (1,3,5)
 
# A2
def f2(a, /, b):
    return a - b
 
print(f2(5, 2), f2(5, b=2))
# my guess: 3  3  if a=3 TypeError
 
# A3
def f3(a, *, b):
    return a - b
 
print(f3(5, b=2))
# my guess: 3  * ater keyword only   rule :  only pos / pos or key * key only
 
# A4
args = (1, 2)
kw = {"c": 9}
 
def f4(a, b, c=0):
    return a + b + c
 
print(f4(*args, **kw), f4(*[1, 2], c=1))
# my guess: 12  4
 
# A5
print("a", "b", sep="-", end="!\n")
# my guess:  a-b!
 
# A6
def f6(a, b=1, *, c=2, d=3):
    return (a, b, c, d)
 
print(f6(0, 5, d=9))
# my guess: (0,5,2,9)
 
# A7
print(max([], default="none"), sorted([3, 1, 2], reverse=True), "a b c".split(maxsplit=1))
# my guess:  none  [3,2,1]  ["a","b c"]
 
print("--- PART B: code it ---")
 
# B1. describe(name, age, city="?") returns the text "<name> (<age>) from <city>".
def describe(name, age, city="?"):
    return f"{name} ({age}) from {city}"
assert describe("Ann", 30) == "Ann (30) from ?" and describe("Ann", 30, "Rome") == "Ann (30) from Rome"
assert describe(age=4, name="Bo") == "Bo (4) from ?" and describe("Cy", city="Oslo", age=9) == "Cy (9) from Oslo"
 
# B2. scale(x, /, factor=2): x must be given by POSITION only; factor may be given either way. Returns x * factor.
import inspect
def scale(x, /, factor=2):
    return x * factor
assert scale(3) == 6 and scale(3, 4) == 12 and scale(3, factor=5) == 15
assert inspect.signature(scale).parameters["x"].kind == inspect.Parameter.POSITIONAL_ONLY
 
# B3. fit(data, *, steps, rate=0.1): steps must be given BY NAME. Return (len(data), steps, rate).
def fit(data, *, steps, rate=0.1):
    return (len(data), steps, rate)
assert fit([1, 2], steps=5) == (2, 5, 0.1) and fit([], rate=0.5, steps=1) == (0, 1, 0.5)
assert inspect.signature(fit).parameters["steps"].kind == inspect.Parameter.KEYWORD_ONLY
 
# B4. connect(host, port=80, secure=False) returns the tuple (host, port, secure). Then call it by unpacking
#     a list and a dict: result = connect(*args, **kwargs).
def connect(host, port=80, secure=False):
    return (host,port,secure)
args = ["db.local"]
kwargs = {"port": 5432, "secure": True}
result = connect(*args,**kwargs)
assert result == ("db.local", 5432, True) and connect("x") == ("x", 80, False)
 
# B5. sort_by(items, key=None, reverse=False): a NEW sorted list using sorted() with those options.
def sort_by(items, key=None, reverse=False):
    return sorted(items,key=key,reverse=reverse)
words = ["bb", "a", "ccc"]
assert sort_by(words) == ["a", "bb", "ccc"] and sort_by(words, key=len, reverse=True) == ["ccc", "bb", "a"] and words == ["bb", "a", "ccc"]
 
# B6. with_overrides(defaults, **overrides): a NEW dict of the defaults updated by the overrides; defaults must stay unchanged.
def with_overrides(defaults, **overrides):
    results = copy.deepcopy(defaults)
    for key,val in overrides.items():
        results[key] = val
    return results
    
base = {"lr": 0.1, "steps": 10}
assert with_overrides(base, lr=0.5, extra=1) == {"lr": 0.5, "steps": 10, "extra": 1} and base == {"lr": 0.1, "steps": 10}
assert with_overrides({}) == {}
 
# B7. Which call style? Write call_all(func, positional, named) that calls func(*positional, **named) and returns the result.
def call_all(func,positional , named):
    return func(*positional,**named)
assert call_all(sorted, [[3, 1, 2]], {"reverse": True}) == [3, 2, 1] and call_all(max, [[1, 2]], {"default": 0}) == 2
assert call_all(str.split, ["a-b-c", "-"], {"maxsplit": 1}) == ["a", "b-c"]
 
# B8. split_items(items, fraction=0.2, *, shuffle=False, seed=0): returns (first, second) where second holds
#     int(len(items) * fraction) items. With shuffle=True the order comes from random.Random(seed) shuffling the
#     POSITIONS, so the same seed always gives the same split. The input list must not change.
import random

def split_items(items, fraction=0.2, *, shuffle=False, seed=0):
    seq = list(items)
    if shuffle:
        random.Random(seed).shuffle(seq)
    cut = len(seq) - int(len(seq) * fraction)
    return seq[:cut], seq[cut:]

items = list(range(10))
assert split_items(items) == (list(range(8)), [8, 9]) and split_items(items, 0.5) == ([0, 1, 2, 3, 4], [5, 6, 7, 8, 9])
a1 = split_items(items, shuffle=True, seed=1)
assert a1 == split_items(items, shuffle=True, seed=1) and sorted(a1[0] + a1[1]) == items and len(a1[1]) == 2
assert a1 != split_items(items, shuffle=True, seed=2) and items == list(range(10))
assert split_items([], 0.3) == ([], []) and split_items([1, 2, 3], 0.2) == ([1, 2, 3], [])
 
print("--- PART C: explain in your own words ---")
# C1. What do the `/` and `*` markers in a def line mean (A2, A3)? Give one reason to use each.
# my answer:  positional / positional or keyword * keywords only
# C2. What is the order rule for a call such as f(1, 2, c=3)? What is the order rule in a def line?
# my answer: left to right
# C3. How do *args and **kwargs in a CALL (A4, B4, B7) differ from the same symbols in a DEF line?
# my answer: * and ** it packs eveything into tuple and dictionary it packs manually, but in def line we should cuatuiously give specific type
print("ALL CHECKS PASSED")

 
# ======================================================================
# *args and **kwargs   [Phase 9 - Functions]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: wrappers that forward unknown options to another function, and configs that arrive as dicts,
# are everywhere in research code. You must be fluent with collecting and unpacking arguments.
print("--- PART A: predict the output ---")
 
# A1
def f1(*args):
    return args
 
print(f1(), f1(1), f1(1, 2))
# my guess: () (1,)  (1,2)
 
# A2
def f2(**kw):
    return kw
 
print(f2(a=1, b=2), f2())
# my guess: {'a':1,'b':2}  {}
 
# A3
def f3(a, *rest, **opts):
    return (a, rest, opts)
 
print(f3(1, 2, 3, x=4))
# my guess:(1,(2,3),{'x':4})
 
# A4
L = [1, 2, 3]
print(*L, sep="|")
print(max(*L), [*L, 4], {**{"a": 1}, "b": 2})
# my guess: 1|2|3  
#           3   [1,2,3,4]  {'a':1,"b':2"}
 
# A5
def f5(*args):
    args = list(args)
    args.append(9)
    return args
 
t = (1, 2)
print(f5(*t), t)  # unpacks into 1,2 then packed into *args def line
# my guess:  [1,2,9]  (1 2)
 
# A6
def f6(*nums):
    return sum(nums) / len(nums) if nums else None
 
print(f6(1, 2, 3), f6())
# my guess: 2.0  None
 
# A7
def f7(a, b):
    return a - b
 
pair = {"b": 1, "a": 10}
print(f7(**pair))
# my guess: 9
 
print("--- PART B: code it ---")
 
# B1. total(*numbers): the sum of any number of arguments (none -> 0).
def total(*args):
    if not args:
        return 0
    return sum(args)
assert total() == 0 and total(1) == 1 and total(1, 2, 3) == 6
 
# B2. mean_of(*values): the average as a float, or None when no values are given.
def mean_of(*args):
    if not args:
        return None
    sums = sum(args)
    return sums/len(args)
assert mean_of(1, 2, 3, 4) == 2.5 and mean_of() is None and mean_of(5) == 5.0
 
# B3. describe_fields(**fields): the text "a=1, b=2" with the keys in ALPHABETICAL order ("" when there are none).
def describe_fields(**fields):
    result_str=""
    if not fields:
        return result_str
    temp = dict(sorted(fields.items()))
    return ", ".join(f"{k}={v}" for k,v in sorted(fields.items()))
assert describe_fields(b=2, a=1) == "a=1, b=2" and describe_fields() == "" and describe_fields(x="y") == "x=y"
 
# B4. forward(func, *args, **kwargs): call func with exactly those arguments and return its result.
def forward(func, *args, **kwargs):
    return func(*args,**kwargs)
assert forward(sorted, [3, 1, 2], reverse=True) == [3, 2, 1] and forward(max, 1, 5, 3) == 5 and forward(str.join, "-", ["a", "b"]) == "a-b"
 
# B5. merge(*dicts): one NEW dict; later dicts win on shared keys; no arguments -> {}. Inputs must not change.
def merge(*dicts):
    return {k: v for d in dicts for k, v in d.items()}

a, b = {"x": 1, "y": 2}, {"y": 3}
assert merge(a, b) == {"x": 1, "y": 3} and a == {"x": 1, "y": 2} and merge() == {} and merge({}, {}) == {}
 
# B6. first_and_rest(*items): (first item, list of the others). No items -> (None, []).
def first_and_rest(*items):
    if not items:
        return (None,[])
    first,*last=items
    return first,last
assert first_and_rest(1, 2, 3) == (1, [2, 3]) and first_and_rest() == (None, []) and first_and_rest(7) == (7, [])
 
# B7. pick(d, *keys): a NEW dict with only those keys of d that exist (missing keys are ignored).
def pick(d, *keys):
    if not keys or not d:
        return {}
    results_dict={}
    for i in keys:
        if i in d:
            results_dict[i] = d.get(i)  # uswe comprehension
    return results_dict

assert pick({"a": 1, "b": 2}, "a", "z") == {"a": 1} and pick({"a": 1}) == {} and pick({}, "a") == {}
 
# B8. clamp_all(*values, lo=0, hi=1): every value limited to lo..hi, as a list. lo and hi can only be given by name.
def clamp_all(*values, lo=0, hi=1): 
    out=[]
    for i in values:
        if i<=lo:
            out.append(lo)
        elif i >= hi:
            out.append(hi)
        else:
            out.append(i)
    return out
assert clamp_all(-1, 0.5, 2) == [0, 0.5, 1] and clamp_all(5, 6, hi=5) == [5, 5] and clamp_all() == []
 
# B9. config(**overrides): returns a NEW dict of DEFAULTS updated with the overrides. DEFAULTS itself must never change.
DEFAULTS = {"lr": 0.1, "steps": 10}
def config(**overrides):
    return {**DEFAULTS,**overrides}
c = config(lr=0.5)
c["steps"] = 99
assert c == {"lr": 0.5, "steps": 99} and DEFAULTS == {"lr": 0.1, "steps": 10} and config() == DEFAULTS and config() is not DEFAULTS
 
# B10. count_args(*args, **kwargs) returns (number of positional arguments, number of keyword arguments).
def count_args(*args, **kwargs):
    return len(args),len(kwargs)
assert count_args() == (0, 0) and count_args(1, 2, a=3) == (2, 1) and count_args(*[1, 2, 3], **{"x": 1, "y": 2}) == (3, 2)
 
print("--- PART C: explain in your own words ---")
# C1. What type is args and what type is kwargs inside the function? Can you change args?
# my answer: tuple , dict , no change its tuple
# C2. State the full order rule of a def line using all kinds of parameters, and show one example.
# my answer: positional / pos or key or keyword
# C3. Why do wrapper functions use func(*args, **kwargs)? What breaks if you write func(args, kwargs) instead?
# my answer: tuple and set cant packs for wrppaer func so
print("ALL CHECKS PASSED")



# ======================================================================
# Scope: local and global   [Phase 9 - Functions]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: hidden global state makes experiments irreproducible, and closures (functions that remember
# values) are how counters, caches and seeded random streams are built. You must know which name a line really refers to.
import random
 
print("--- PART A: predict the output ---")
 
# A1
x = 1
 
def f1():
    x = 2
    return x
 
print(f1(), x)
# my guess:2  1
 
# A2
x = 1
 
def f2():
    global x
    x = 2
 
f2()
print(x)
# my guess: 2
 
# A3
count = 0
 
def inc():
    global count
    count += 1
 
inc()
inc()
print(count)
# my guess: 2
 
# A4
def outer():
    n = 0
 
    def step():
        nonlocal n
        n += 1
        return n
 
    return step
 
c = outer()
print(c(), c(), c())
# my guess: 1 2 3 
 
# A5
x = "global"
 
def f5():
    x = "enclosing"
 
    def g():
        return x
 
    return g()
 
print(f5())
# my guess: enclosing
 
# A6
def f6():
    L = [1]
 
    def g():
        L.append(2)
 
    g()
    return L
 
print(f6())
# my guess: [1,2]
 
# A7
for i in range(3):
    pass
 
def f7():
    return i
 
print(f7())
# my guess: 2
 
# A8
x = 10
 
def f8(x=x):
    return x
 
x = 20
print(f8(), x)
# my guess: 10   20
 
# A9
[zq for zq in range(2)]
print("zq" in globals())
# my guess: False 
 
print("--- PART B: code it ---")
 
# B1. record_call() adds one to the module-level counter `calls` every time it is called.
calls = 0
def record_call():
    global calls
    calls += 1
    return
record_call()
record_call()
record_call()
assert calls == 3
 
# B2. make_counter(start=0): returns a function; each call of that function returns the next number (start+1, start+2, ...).
#     Two counters must be independent.
def make_counter(start=0):
    counter = start

    def step():
        nonlocal counter
        counter+=1
        return counter

    return step
c1, c2 = make_counter(), make_counter(10)
assert [c1(), c1(), c1()] == [1, 2, 3] and c2() == 11 and c1() == 4
 
# B3. Build the list `scalers` of three functions so that scalers[i](10) == 10 * (i + 1) (beware late binding in loops).
def make_mulpliers(n):
    return lambda x: x*n
scalers = [make_mulpliers(i) for i in range(1,4)]
assert [s(10) for s in scalers] == [10, 20, 30]
 
# B4. make_mean_tracker(): returns update(x) that remembers every value it has seen and returns the running mean (float).
def make_mean_tracker():
    sum = 0
    len = 0
    def mean(num):
        nonlocal sum
        nonlocal len
        sum += num
        len += 1
        return sum/len
    return mean
t1, t2 = make_mean_tracker(), make_mean_tracker()
assert [t1(2), t1(4), t1(9)] == [2.0, 3.0, 5.0] and t2(10) == 10.0
 
# B5. reset_history() makes the module-level `history` a NEW empty list (rebinding needs `global`).
history = []
alias = history
def reset_history():
    global history
    history = list()
history.append(1)
reset_history()
assert history == [] and history is not alias and alias == [1]
 
# B6. make_cached(func): returns a wrapper taking one argument that calls func only the FIRST time for each argument.
log = []
def make_cached(func):
    dict_cache={}
    def wrapper(*args):
        key = args[0]
        if key in dict_cache:
            return dict_cache[key]
        val = func(key)
        dict_cache[key] = val
        return val
    return wrapper
def slow(x):
    log.append(x)
    return x * x
 
# TODO: your code here
fast = make_cached(slow)
assert [fast(3), fast(3), fast(4)] == [9, 9, 16] and log == [3, 4]
 
# B7. compose_all(*funcs): returns a function that applies the funcs from RIGHT to LEFT: compose_all(f, g, h)(x) = f(g(h(x))).
#     With no functions it returns its argument unchanged.
def compose_all(*funcs):
    def apply(x):
        for f in reversed(funcs):
            x = f(x)
        return x
    return apply

assert compose_all(str, abs)(-3) == "3" and compose_all()(5) == 5 and compose_all(len, str.strip, str.upper)("  ab ") == 2
 
# B8. make_rng(seed): returns a function that gives the next random float in [0, 1) from its OWN random.Random(seed).
#     Same seed -> same sequence; different generators must not disturb each other.
def make_rng(seed):
    rng = random.Random(seed)
    def next_val(): 
        return rng.random()
    return next_val
a, b, c = make_rng(42), make_rng(42), make_rng(7)
first = [a() for _ in range(3)]
assert first == [b() for _ in range(3)] and first != [c() for _ in range(3)] and all(0 <= v < 1 for v in first)
 
print("--- PART C: explain in your own words ---")
# C1. State the LEGB lookup order and which keyword reaches each outer level (global, nonlocal).
# my answer: Local,Enclosre,Global,Built-In pyhtons earch fro varibale name global and enclosures
# C2. Why does f6 in A6 need no `nonlocal` while A4's step does?
# my answer: when reassing variable need nonlocal other mutable modifcaiton no need nonlocal
# C3. Why do researchers avoid module-level state that functions modify (A3, B1)? What do closures or arguments give instead?
# my answer: mix with global update and local update cant find who update 
print("ALL CHECKS PASSED")



# ======================================================================
# Lambda functions   [Phase 9 - Functions]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: sorting, ranking and picking records by a computed field (key=...) is daily work, and tiny
# throwaway functions keep that code short. Knowing when a lambda is too much is part of writing readable code.
from functools import reduce
from operator import itemgetter
 
print("--- PART A: predict the output ---")
 
# A1
f = lambda x, y=2: x * y
print(f(3), f(3, 3), (lambda: 5)())
# my guess: 6  9  5
 
# A2
print(sorted(["bb", "a", "ccc"], key=lambda s: -len(s)))
# my guess: ["ccc","bb","a"]
 
# A3
fs = [lambda: i for i in range(3)]
print([g() for g in fs])
# my guess: [2,2,2]
 
# A4
print((lambda *a, **k: (a, k))(1, 2, x=3))
# my guess: ((1,2),{'x'=3})
 
# A5
pairs = [(1, "b"), (1, "a"), (0, "z")]
print(sorted(pairs), sorted(pairs, key=lambda p: p[1]), max(pairs, key=lambda p: p[0]))
# my guess: [(0, "z"),(1, "a"), (1, "b")]   [(1, "a"), (1, "b"),(0, "z")]    (1, "b")
 
# A6
print(list(map(lambda x: x * 2, [1, 2])), list(filter(lambda x: x % 2, range(5))))
# my guess: [2,4]  [0,1,2,1,2]
 
# A7
sign = lambda x: "pos" if x > 0 else "neg"
print(sign(1), sign(0))
# my guess: "pos"  "neg"
 
print("--- PART B: code it ---")
 
# B1. ranked_names(records): records are dicts {"name": ..., "score": ...}. Return the NAMES ordered by score
#     descending, ties alphabetical, using ONE sorted() call with a lambda key.
def ranked_names(records):
    if not records:
        return []
    temp_diction={dic["name"]:dic["score"] for dic in records}
    ret = dict(sorted(temp_diction.items(),key=lambda item:(item[0],-item[1])))
    return list(ret.keys())
recs = [{"name": "Cy", "score": 5}, {"name": "Ann", "score": 9}, {"name": "Bo", "score": 9}]
assert ranked_names(recs) == ["Ann", "Bo", "Cy"] and ranked_names([]) == [] and recs[0]["name"] == "Cy"
 
# B2. by_last_letter(words): words sorted by their last letter, ties by the word itself.
def by_last_letter(words):
    return sorted(words,key=lambda x:(x[-1],x))
assert by_last_letter(["bob", "aa", "ab", "ba"]) == ["aa", "ba", "ab", "bob"] and by_last_letter([]) == []
 
# B3. longest(words): the first of the longest words (None for an empty list). Use max with key.
def longest(words):
    if not words:
        return None
    return max(words, key=len, default=None)
assert longest(["aa", "b", "cc"]) == "aa" and longest([]) is None and longest(["x"]) == "x"
 
# B4. calculate(op, a, b): look the operator up in a dict of lambdas {"+", "-", "*", "/"}; unknown operator -> None.
#     Division by zero must give None as well (no crash).
def calculate(op, a, b):
    if b == 0:
        return None
    dict_op_lambda = {
        "+":lambda x,y: x+y,
        "-":lambda x,y: x-y,
        "*":lambda x,y: x*y,
        "/":lambda x,y: x/y
    }
    return dict_op_lambda[op](a,b) if op in dict_op_lambda else None
assert calculate("+", 2, 3) == 5 and calculate("/", 1, 4) == 0.25 and calculate("/", 1, 0) is None and calculate("^", 1, 2) is None
 
# B5. adders: a list of three functions where adders[i](x) == x + i (use a lambda that returns a lambda, or a default
#     argument, to avoid late binding).
make_adder = lambda n: (lambda x: x + n)
adders = [make_adder(i) for i in range(3)]
assert [f(10) for f in adders] == [10, 11, 12]
 
# B6. Sort people by age, ties by name, with ONE tuple key; then show two stable sorts give the same answer.
people = [("Cy", 30), ("Ann", 25), ("Bo", 30), ("Di", 25)]
one_pass = two_pass = None
one_pass = sorted(people ,key=lambda x:(x[1],x[0]) )
two_pass=one_pass
assert one_pass == two_pass == [("Ann", 25), ("Di", 25), ("Bo", 30), ("Cy", 30)]
 
# B7. product(values) with functools.reduce and a lambda (an empty list gives 1).
def product(list_num):
    return reduce(lambda a,b: a*b,list_num,1)
assert product([2, 3, 4]) == 24 and product([]) == 1 and product([5]) == 5
 
# B8. top_by(records, field, k): the k records with the biggest record[field], biggest first (ties keep input order).
def top_by(records, field, k):
    if not records or k == 0:
        return []
    return sorted(records,key=lambda item: (-(item[field])))[:k]
rows = [{"id": 1, "v": 5}, {"id": 2, "v": 9}, {"id": 3, "v": 9}, {"id": 4, "v": 1}]
assert [r["id"] for r in top_by(rows, "v", 3)] == [2, 3, 1] and top_by(rows, "v", 0) == [] and top_by([], "v", 2) == []
 
# B9. Fix the late-binding bug: make `checks` a list of three functions where checks[i](x) is True when x > i * 10.
checks = [lambda numss,i=i: numss > i*10 for i in range(3)]
assert [c(15) for c in checks] == [True, True, False] and [c(5) for c in checks] == [True, False, False]
 
# B10. Sort the records by "score" using operator.itemgetter instead of a lambda.
by_score = None
recs = [{"name": "Cy", "score": 5}, {"name": "Ann", "score": 9}, {"name": "Bo", "score": 9}]
by_score = sorted(recs,key=itemgetter("score"))
assert [r["name"] for r in by_score] == ["Cy", "Ann", "Bo"]
 
print("--- PART C: explain in your own words ---")
# C1. What can a lambda contain, and why can't it hold several statements? When should you write a def instead?
# my answer: it contains fuintion instance, it one liner anonmyous func so no sevreral statments, need sevreral stamemetn write def
# C2. What is a `key=` function and how many times is it called per item?
# my answer: ke= lambda function this one liner fucntion called each time per item
# C3. Name two alternatives to a simple lambda key that need no lambda at all.
# my answer: itemgetter
print("ALL CHECKS PASSED")




# ======================================================================
# Built-in functions: map, filter, sorted and friends   [Phase 9 - Functions]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: the built-ins are fast, tested and expected by every reader. Knowing map/filter/sorted/sum/any/
# all/zip/enumerate/min/max and their edge cases (laziness, stability, empty input, bool-is-int) saves hand-written loops.
import math
from itertools import chain
 
print("--- PART A: predict the output ---")
 
# A1
print(list(map(int, ["1", "2"])), list(map(lambda a, b: a + b, [1, 2], [10, 20, 30])))
# my guess: [1,2]  [11,22]
 
# A2
print(list(filter(None, [0, 1, "", 2])), list(filter(str.isdigit, ["1", "a", "2"])))
# my guess: [1,2]   ["1","2"]
 
# A3
print(sorted("bca"), sorted({3: "x", 1: "y"}), sorted([3, 1, 2], key=lambda v: -v), sorted(["b", "A"], key=str.lower))
# my guess: ['a','b','c']   [1,3]   [3,2,1]   ["A","b"]
 
# A4
print(sum([], 5), sum(range(5)), min(3, 1, 2), max("a", "bb", key=len), abs(-3), divmod(7, 2), pow(2, 10, 1000), round(2.675, 2))
# my guess: 5  10  1  "bb"  3  (3,1)  24  2.67
 
# A5
print(any([]), all([]), any(x > 1 for x in [1, 2]), list(zip("ab", [1, 2])), list(enumerate("ab", 1)), list(reversed([1, 2, 3])))
print(len({1, 1}), isinstance(3, int), isinstance(True, int), type(3) is int, type(True) is int)
# my guess:  False True  True  [('a',1),('b',2)]   [(1,'a'),(2,'b')]   [3,2,1]
#            1    True   True   True    False ( bool has abstract over int )
 
# A6
print(list(map(str.upper, "ab")), "".join(map(str, [1, 2, 3])), list(map(len, ["a", "bb"])), sum(map(int, "123")))
# my guess:  ['A','B']   "123"  [1,2]   6 
 
# A7
m = map(print, [1, 2])
print("before")
list(m)
# my guess:  "before"  [1,2]
 
# A8
print(sorted(["bb", "a", "cc", "d"], key=len))
# my guess:  ['a','d','bb','cc']
 
print("--- PART B: code it ---")
 
# B1. clean_lines(lines): strip every line, drop the ones that become empty, lowercase the rest (use map and filter).
def clean_lines(lines):
    return list(map(str.lower,list(filter(None,list(map(str.strip,lines))))),)
assert clean_lines(["  Hello ", "", "   ", "BYE"]) == ["hello", "bye"] and clean_lines([]) == []
 
# B2. is_number(s): True for texts like "12", "-3", "2.5", ".5", "5."; False for "", "-", ".", "1.2.3", "a1".
#     Then to_floats(tokens) returns the floats of the valid tokens only (use filter and map).
def is_number(t):
    try:
        return math.isfinite(float(t))
    except (ValueError,TypeError):
        return False

def to_floats(iters):
    return list(map(float,filter(is_number,iters)))
assert [is_number(t) for t in ["12", "-3", "2.5", ".5", "5.", "", "-", ".", "1.2.3", "a1"]] == [True, True, True, True, True, False, False, False, False, False]
assert to_floats(["1", "x", "2.5", "-1", ""]) == [1.0, 2.5, -1.0] and to_floats([]) == []
 
# B3. natural_sorted(names): sort so that "item2" comes before "item10": text part first, then the number part as an int
#     (names without digits sort as number 0).
import re
def natural_sorted(names):
    if not names:
        return []
    return sorted(names,key = lambda s: (re.match(r"(\D+)(\d*)", s).group(1), int(re.match(r"(\D+)(\d*)", s).group(2) or 0)))
assert natural_sorted(["item10", "item2", "item1", "apple"]) == ["apple", "item1", "item2", "item10"] and natural_sorted([]) == []
 
# B4. argsort(values, reverse=False): the positions that would sort the values (ties keep their original order,
#     even when reverse=True).
def argsort(values, reverse=False):
    return sorted(range(len(values)), key=values.__getitem__, reverse=reverse)

assert argsort([30, 10, 20, 10]) == [1, 3, 2, 0] and argsort([30, 10, 20, 10], reverse=True) == [0, 2, 1, 3] and argsort([]) == []
 
# B5. is_sorted(values): True when every item is >= the one before it (empty and single lists are sorted). Use all() and zip().
def is_sorted(values):
    return all(x<=y for (x,y) in zip(values,values[1:]))
assert is_sorted([1, 2, 2, 3]) and is_sorted([]) and is_sorted([5]) and not is_sorted([2, 1])
 
# B6. mean_abs_diff(a, b): the average of |a[i] - b[i]|; None when the lists differ in length or are empty.
def mean_abs_diff(a, b):
    if ( not a or not b) or len(a) != len(b):
        return None
    sum = 0
    for x,y in zip(a,b):
        sum += abs(x-y)
    return sum/len(a)
assert mean_abs_diff([1, 2, 3], [2, 2, 5]) == 1.0 and mean_abs_diff([], []) is None and mean_abs_diff([1], [1, 2]) is None
 
# B7. flatten_once(nested): join a list of lists into one list using itertools.chain.from_iterable.
def  flatten_once(nested):
    return list(chain.from_iterable(nested))
assert flatten_once([[1, 2], [], [3]]) == [1, 2, 3] and flatten_once([]) == [] and flatten_once(["ab", "c"]) == ["a", "b", "c"]
 
# B8. partition(items, predicate): (items where predicate is True, items where it is False), both in input order.
def partition(items, predicate):
    if not items:
        return [],[]
    list1=[i for i in items if predicate(i)]
    list2=list(set(items)-set(list1))
    return list1,list2
assert partition([1, 2, 3, 4], lambda v: v % 2 == 0) == ([2, 4], [1, 3]) and partition([], bool) == ([], [])
 
# B9. best_item(items, key, default=None): the item with the biggest key(item); default for an empty list.
def best_item(items, key, default=None):
    if not items:
        return default
    return max(sorted(items),key=key)
assert best_item(["a", "ccc", "bb"], len) == "ccc" and best_item([], len, "none") == "none" and best_item([], len) is None
 
# B10. kind_of(v): "bool", "int", "float", "text", "list" or "other". Careful: True is also an int!
def kind_of(v):
    if isinstance(v,bool):
        return "bool"
    if isinstance(v,int):
        return "int"
    if isinstance(v,float):
        return "float"
    if isinstance(v,str):
        return "text"
    if isinstance(v,list):
        return "list"
    return "other"
assert [kind_of(v) for v in [3, 3.0, "a", [1], True, None, (1,)]] == ["int", "float", "text", "list", "bool", "other", "other"]
 
print("--- PART C: explain in your own words ---")
# C1. map/filter return lazy iterators (A7). What follows for printing them, reusing them, and for side effects like print?
# my answer:  not print lazy iter
# C2. When do you prefer a comprehension over map/filter, and when is map(str.upper, items) nicer?
# my answer: when same size of result came need comprehension when lazy iterator needed
# C3. List three edge cases built-ins handle differently on EMPTY input (A4, A5, B9).
# my answer:  all any 
# C4. Why does sorted(..., key=...) keep equal items in their original order, and why does that matter (B4)?
# my answer: sorted means rearrange not filter or drop 
print("ALL CHECKS PASSED")




# ======================================================================
# Function practice checkpoint   [Phase 10 - Checkpoint]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: this day builds the small reusable tools of a real experiment: scoring, splitting, batching,
# configuring, streaming statistics - each with defined edge cases, no hidden state and reproducible behaviour.
import math
import random
 
print("--- PART A: mixed predictions ---")
 
# A1
def f1(a, b=[], *args, c=1, **kw):
    return (a, b, args, c, kw)
 
print(f1(1))
print(f1(1, [2], 3, 4, c=5, d=6))
# my guess: (1,[],(),1,{})
(1,[2],(3,4),6,{'d':6})
 
# A2
def make():
    total = 0
 
    def add(x):
        nonlocal total
        total += x
        return total
 
    return add
 
p, q = make(), make()
print(p(1), p(2), q(10))
# my guess: 1  3   10
 
# A3
data = [("b", 2), ("a", 2), ("c", 1)]
print(sorted(data, key=lambda t: (t[1], t[0])), max(data, key=lambda t: t[1]))
# my guess:  [("c", 1),("a", 2), ("b", 2)]  ("b", 2)
 
# A4
print(list(map(lambda x: x ** 2, filter(lambda x: x % 2, range(6)))))
# my guess:  [1,9,25]
 
# A5
def f5(d, k, v):
    d[k] = v
    return d
 
box = {}
print(f5(box, "a", 1) is box, box)
# my guess: True  {'a':1}  
 
# A6
def g6(x, acc=[]):
    acc.append(x)
    return len(acc)
 
print(g6(1), g6(2), g6(3))
# my guess: 1  2  3
 
print("--- PART B: research-code mini projects (each with its edge cases) ---")
 
# P1. outcome_counts(answers, guesses): both lists hold 0/1. Return (hits, false_alarms, misses, correct_rejections):
#     hit = answer 1 & guess 1, false alarm = answer 0 & guess 1, miss = answer 1 & guess 0, correct rejection = both 0.
#     Lists of different length -> None.
#     scores_from_counts(hits, false_alarms, misses): (precision, recall, f1) where precision = hits / (hits + false_alarms),
#     recall = hits / (hits + misses), f1 = 2*precision*recall / (precision + recall); any zero denominator gives 0.0.
def outcome_counts(answers, guesses):
    if len(answers) != len(guesses):
        return None
    hits, false_alarms, misses, correct_rejections = 0,0,0,0
    if (not answers or not guesses):
        return (hits, false_alarms, misses, correct_rejections)
    for ans,guess in zip(answers,guesses):
        if ans == 1 and guess == 1:
            hits += 1
        elif ans == 0 and guess == 1:
            false_alarms += 1
        elif ans == 1 and guess == 0:
            misses += 1
        else:
            correct_rejections += 1
    return (hits, false_alarms, misses, correct_rejections)

def scores_from_counts(hits, false_alarms, misses):
    precision = hits / (hits + false_alarms) if (hits + false_alarms) != 0 else 0.0
    recall = hits / (hits + misses) if (hits + misses) != 0 else 0.0
    f1 = 2*precision*recall / (precision + recall) if (precision + recall)!=0 else 0.0
    return (precision, recall, f1)
assert outcome_counts([1, 1, 0, 0, 1], [1, 0, 0, 1, 1]) == (2, 1, 1, 1) and outcome_counts([], []) == (0, 0, 0, 0) and outcome_counts([1], []) is None
p_, r_, f_ = scores_from_counts(2, 1, 1)
assert math.isclose(p_, 2 / 3) and math.isclose(r_, 2 / 3) and math.isclose(f_, 2 / 3)
assert scores_from_counts(0, 0, 0) == (0.0, 0.0, 0.0) and scores_from_counts(0, 3, 2) == (0.0, 0.0, 0.0)
 
# P2. fold_indexes(n, k): k lists of positions 0..n-1 where list i holds the positions p with p % k == i.
#     k > n gives some empty lists; k <= 0 gives [].
def fold_indexes(n, k):
    result = [[] for _ in range(k)]
    if k<=0:
        return []
    for p in range(n):
        result[p%k].append(p)
    return result
assert fold_indexes(7, 3) == [[0, 3, 6], [1, 4], [2, 5]] and fold_indexes(2, 4) == [[0], [1], [], []]
assert fold_indexes(0, 2) == [[], []] and fold_indexes(5, 0) == [] and fold_indexes(5, -1) == []
 
# P3. batches(items, size, *, drop_last=False): a GENERATOR yielding consecutive slices of length size.
#     The last short slice is skipped when drop_last is True. size <= 0 yields nothing. Works on huge ranges lazily.
def batches(items, size, *, drop_last=False):
    if size <= 0:
        return
    for i in range(0, len(items), size):
        batch = items[i : i + size]
        if drop_last and len(batch) < size:
            break
        yield batch

assert list(batches([1, 2, 3, 4, 5], 2)) == [[1, 2], [3, 4], [5]] and list(batches([1, 2, 3, 4, 5], 2, drop_last=True)) == [[1, 2], [3, 4]]
assert list(batches([], 3)) == [] and list(batches([1], 0)) == [] and list(batches([1, 2], -1)) == []
g = batches(range(10 ** 9), 4)
assert list(next(g)) == [0, 1, 2, 3] and list(next(g)) == [4, 5, 6, 7]
 
# P4. pipeline(*steps): returns a function that applies the steps LEFT to RIGHT (no steps -> returns its input).
def pipeline(*steps):
    def inner(input):
        for f in steps:
            input = f(input)
        return input
    return inner
double_all = lambda v: [x * 2 for x in v]
scale01 = lambda v: [(x - min(v)) / (max(v) - min(v)) for x in v] if v and max(v) != min(v) else [0.0 for _ in v]
assert pipeline(double_all, scale01)([1, 2, 3]) == [0.0, 0.5, 1.0] and pipeline()("same") == "same" and pipeline(double_all, scale01)([]) == []
 
# P5. build_config(defaults, **overrides): returns (config, unknown) where config = defaults updated ONLY by the overrides whose
#     key exists in defaults, and unknown = sorted list of override keys that do not exist. defaults must not change.
def  build_config(defaults, **overrides):
    config = copy.deepcopy(defaults)
    unknown=[]
    for k,v in overrides.items():
        if k in config:
            config[k] = v
        else:
            unknown.append(k)
    unknown = sorted(unknown)
    return (config, unknown)
base = {"lr": 0.1, "steps": 10}
cfg, unk = build_config(base, steps=5, rate=1, mode="x")
assert cfg == {"lr": 0.1, "steps": 5} and unk == ["mode", "rate"] and base == {"lr": 0.1, "steps": 10}
assert build_config({}, a=1) == ({}, ["a"]) and build_config(base) == (base, []) and build_config(base)[0] is not base
 
# P6. top_k_by(records, field, k=3, *, largest=True): the k records with the biggest (or smallest) record[field];
#     ties keep input order; k <= 0 -> []; input unchanged.
def top_k_by(records, field, k=3, *, largest=True):
    if k<= 0:
        return []
    return sorted(records,key=lambda item:item[field],reverse=largest)[:k]
rows = [{"id": 1, "v": 5}, {"id": 2, "v": 9}, {"id": 3, "v": 9}, {"id": 4, "v": 1}]
assert [r["id"] for r in top_k_by(rows, "v")] == [2, 3, 1] and [r["id"] for r in top_k_by(rows, "v", 2, largest=False)] == [4, 1]
assert top_k_by(rows, "v", 0) == [] and top_k_by([], "v") == [] and len(rows) == 4
 
# P7. scores_to_shares(values): turn scores into numbers that add up to 1: e^v / sum(e^v), computed safely by
#     subtracting the maximum first. Empty -> [].
def scores_to_shares(values):
    if not values:
        return []
    maxi=max(values)
    exps = [math.exp(x-maxi) for x in values]
    total = sum(exps)
    return [e/total for e in exps]
shares = scores_to_shares([1000.0, 1001.0, 1002.0])
assert math.isclose(sum(shares), 1.0) and math.isclose(shares[0], 0.0900, abs_tol=1e-3) and math.isclose(shares[2], 0.6652, abs_tol=1e-3)
assert scores_to_shares([]) == [] and scores_to_shares([0.0]) == [1.0] and scores_to_shares([2.0, 2.0]) == [0.5, 0.5]


# P8. make_running_stats(): returns update(x) that returns (count, mean, variance) of everything seen so far, using one pass
#     (Welford: n += 1; delta = x - mean; mean += delta / n; m2 += delta * (x - mean); variance = m2 / n).
#     Each tracker is independent.
def make_running_stats():
    n = 0
    mean = 0.0
    m2 = 0.0

    def update(x):
        nonlocal n, mean, m2
        n += 1
        delta = x - mean
        mean += delta / n
        m2 += delta * (x - mean)
        return (n, mean, m2 / n)

    return update

u1, u2 = make_running_stats(), make_running_stats()
outputs = [u1(x) for x in [2, 4, 4, 4, 5, 5, 7, 9]]
assert outputs[0] == (1, 2.0, 0.0) and outputs[-1][0] == 8 and math.isclose(outputs[-1][1], 5.0) and math.isclose(outputs[-1][2], 4.0)
assert u2(10) == (1, 10.0, 0.0)
 
# P9. group_by(items, key): dict key(item) -> list of the items with that key, in first-seen order of the keys.
def group_by(items, key):
    groups = {}
    for item in items:
        groups.setdefault(key(item), []).append(item)
    return groups

g = group_by(["apple", "avocado", "banana", "blueberry", "cherry"], lambda w: w[0])
assert g == {"a": ["apple", "avocado"], "b": ["banana", "blueberry"], "c": ["cherry"]} and list(g) == ["a", "b", "c"]
assert group_by([], len) == {} and group_by([1, 2, 3, 4], lambda n: n % 2) == {1: [1, 3], 0: [2, 4]}
 
# P10. seeded_sample(items, k, seed): k different items chosen with random.Random(seed).sample (same seed -> same answer),
#      keeping the chosen items in their ORIGINAL order. k > len(items) -> all items (in original order); k <= 0 -> [].
import random
import random

def seeded_sample(items, k, seed):
    if k <= 0 or not items:
        return []
    if k >= len(items):
        return list(items)
    picked_indices = sorted(random.Random(seed).sample(range(len(items)), k))
    return [items[i] for i in picked_indices]

pool = list(range(20))
s1 = seeded_sample(pool, 5, seed=3)
assert s1 == seeded_sample(pool, 5, seed=3) and len(s1) == 5 and s1 == sorted(s1) and set(s1) <= set(pool)
assert seeded_sample(pool, 99, seed=1) == pool and seeded_sample(pool, 0, seed=1) == [] and seeded_sample([], 3, seed=1) == []
 
print("--- PART C: explain in your own words ---")
# C1. List the six places where a function can silently share or lose state, with the fix for each:
#     mutable default, mutating an argument, late-binding lambda, global counter, shared closure, truthiness of a result.
# my answer: mutable default - modifes orignal mutable for all func calls fix:None for mutables  mutating argument-change orig argument so fix:.copy  late-bind:lambda i=i while creating func use default assing as fix for late bind , global counter share across all func and class where it created so fix create locla copy , truhtiness fitler () 
# C2. For each of P1-P10, what edge case would a careless version get wrong?
# my answer: all
# C3. Which functions here are pure (same input -> same output, no side effects) and which carry hidden state on purpose?
# my answer: random
print("ALL CHECKS PASSED")


"""
 