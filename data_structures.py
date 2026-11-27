import math

"""


# 1.Strings - immutables arays of characters 
text = "AI Researcher"
print(text)

print(text[2:9]) #slicing - str[start:stop] since strings are immutable , python safely creates new string objectby copying a slice 

# avoid string creation in loops use collect strings in list and use "".join(my_list)


# 2.Lists - Dynamic Pointer Arrays - not store actual values inside itself , instead it stores a continguous C array of pointers ( memory address ) pointing to PyObject scattered elsewhere in memory

# list1 = list2 only copies the reference ( both name points to same list ) instead .copy() creates a shallow copy - a new list of pointers, but those pointers still aim at the exact same inner objects
lists_1 = [ 1,2,3,4 ]
lists_2 = lists_1

print(lists_1 == lists_2) # checking contents
print(lists_1 is lists_2) # memory address value check

lists_3 = lists_1.copy()
print(id(lists_1[0]) == id(lists_3[0])) # even though new copy ref same value object



# 3.Tuples - lise list , its also array of pointers , without the over-allocated extra space, becuase its cannot grow or shrink , it uses less memory than a list

# when tuple is deleted cannot return return to its memory to OS - its alays cahces empty tuple in shell in an internal free list to reuse instantly

tuple_1 = (1,2,3,4)
print(id(tuple_1))
del tuple_1
tuple_2 = (999,200 , -1 , -2)
print(id(tuple_2)) # since both tuple creates from cahce. did id(memory address) changes ?


# Dictionaries and Sets : powered by Hash Tables behind the scenes

# If an object could change after being placed in a set or dictionary, its hash would change, and Python would look in the wrong memory slot when searching for it later. That is why lists cannot be dictionary keys, while strings and tuples can.

set_1 = {"key1","key2" }
has_key1 = "key1" in set_1
print(set_1)
print(has_key1)

dictionary_1 = {"key1":"val1" , "key2":"val2"}
dictionary_2 = {[1,2,3]:"val1"}  #dictionary_1 = {"key1":"val1" , "key2":"val2"}


# cheat sheet

# ==========================================================================================================================================================
# 2. ADDING ELEMENTS (Append & Specific Index)
# ==========================================================================================================================================================
# Action                 | list                                   | tuple                                      | set                    | dict
# -----------------------|----------------------------------------|--------------------------------------------|------------------------|-------------------------------
# Add / Append           | lst.append(x) (adds to end)            | [X] Not supported (new: t + (x,))          | s.add(x)               | d[key] = val (adds/updates)
# Add at Specific Index  | lst.insert(idx, x) (shifts right)      | [X] Not supported                            | [X] No index exists    | [X] No index (uses keys)
# Add Multiple Items     | lst.extend([x, y])                     | t + (x, y) (creates new tuple)             | s.update([x, y])       | d.update({"k": "v"})

# ==========================================================================================================================================================
# 3. DELETING ELEMENTS (Specific Index, Value, & Whole Object)
# ==========================================================================================================================================================
# Action                 | list                                   | tuple                                      | set                              | dict
# -----------------------|----------------------------------------|--------------------------------------------|----------------------------------|-------------------------------
# Delete at Specific Idx | del lst[idx] (or lst.pop(idx))         | [X] Not supported                          | [X] No index exists              | [X] No index (uses keys)
# Delete by Value / Key  | lst.remove(val) (first match)          | [X] Not supported                          | s.remove(val) / s.discard(val)   | del d[key] (or d.pop(key))
# Empty All Items        | lst.clear() (leaves [])                | [X] Not supported                          | s.clear() (leaves set())         | d.clear() (leaves {})
# Delete Whole Object    | del lst                                | del t                                      | del s                            | del d



# Basic Exercises :

#  Strings (Negative Indexing, Step Slicing, & Key Methods) ---
text = "  AI Researcher  "
print(text[-1])          # Negative indexing: gets last character
print(text[::-1])        # Reverses string using step -1
clean = text.strip()     # Removes leading/trailing spaces -> "AI Researcher"
words = clean.split(" ") # Splits string into a list -> ['AI', 'Researcher']
joined = "-".join(words) # Joins list into string -> "AI-Researcher"
print(clean.lower(), clean.replace("AI", "ML"))



# Sorting & Searching Lists ---
nums = [4, 1, 8, 2]
new_sorted = sorted(nums) # Returns a NEW sorted list (original unchanged)
nums.sort(reverse=True)   # Sorts IN-PLACE (modifies original, returns None)
print(nums.index(8))      # Finds index of value 8
print(nums.count(4))      # Counts occurrences of 4

# --- DAY 14: Tuple Unpacking ---
coords = (10, 20, 30)
x, y, z = coords          # Unpacks values directly into variables
first, *rest = coords     # Extended unpacking: first=10, rest=[20, 30]

# Set Math Operations ---
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(a | b)  # Union: {1, 2, 3, 4, 5, 6} (all unique items)
print(a & b)  # Intersection: {3, 4} (items in BOTH)
print(a - b)  # Difference: {1, 2} (in 'a' but NOT 'b')

# Dictionary Iteration & Safe Lookup ---
student = {"name": "Sam", "role": "Researcher"}
print(student.get("age", "Not Found")) # Safe lookup (avoids KeyError crash)
for k, v in student.items():           # Loop through keys and values together
    print(k, "->", v)

# Nested Data Structures ---
papers = [
    {"title": "Attention Is All You Need", "year": 2017, "tags": ["NLP", "Transformers"]},
    {"title": "ResNet", "year": 2015, "tags": ["CV", "CNN"]}
]
print(papers[0]["tags"][1]) # Accessing nested data -> "Transformers"


"""

"""

# ======================================================================
# Strings: indexing and slicing   [Phase 1 - Strings]
# ======================================================================
print("--- PART A: predict the output ---")
 
# A1
s = "python"
print(s[0], s[-1], s[1:4], s[::-1], s[::2])
# my guess:
 
# A2
print("hello"[10:], "hello"[-3:], "hello"[:-3], "hello"[2:100])
# my guess:
 
# A3
s = "abc"
t = s
s = s + "d"
print(s, t)
# my guess:
 
# A4
print(len("hello world"), "hello"[1:1] == "", "hello"[::-2])
# my guess:
 
print("--- PART B: code it ---")
 
# B1. Pull pieces out of one word using only indexing and slicing
word = "mississippi"
first = last = middle = last_three = every_other = backwards = None
first=word[0]
last=word[-1]
middle=word[len(word)//2]
last_three = word[-3:]
every_other = word[::2]
backwards = word[::-1]
assert (first, last, middle, last_three, every_other, backwards) == ("m", "i", "s", "ppi", "msispi", "ippississim")
 
# B2. Palindrome check (reads the same forwards and backwards)
for text, expected in [("level", True), ("python", False), ("a", True), ("", True), ("abba", True)]:
    is_palindrome = None
    is_palindrome = text == text[::-1]
    assert is_palindrome == expected, text
 
# B3. Split a date string with slices and convert each part to int
date = "2024-03-15"
year = month = day = None
year_str,month_str,day_str = date.split("-")
year, month, day = int(year_str),int(month_str),int(day_str)
assert (year, month, day) == (2024, 3, 15)
 
# B4. Hide all but the last 4 characters with "*"
for card, expected in [("1234567812345678", "************5678"), ("123456789", "*****6789")]:
    masked = None
    last_four = card[-4:]
    partial_len = len(card)-4
    masked = ("*" * partial_len) + last_four
    assert masked == expected
 
# B5. Swap the first and last characters (text has at least 2 characters)
for text, expected in [("hello", "oellh"), ("ab", "ba"), ("python", "nythop")]:
    mid_portion = text[1:-1]
    swapped = text[-1] + mid_portion + text[0]
    print(swapped)
    assert swapped == expected
 
# B6. Split text into a first half and a second half (extra middle char goes to the second half)
for text, exp_first, exp_second in [("abcdefgh", "abcd", "efgh"), ("abcde", "ab", "cde")]:
    first_half = second_half = None
    mid = len(text)//2
    first_half = text[:mid]
    second_half = text[mid:]
    assert (first_half, second_half) == (exp_first, exp_second)
 
# B7. Count positions where a letter equals the letter right after it ("ss", "ss", "pp")
word = "mississippi"
double_count = sum(word[idx-1] == word[idx] for idx,val in enumerate(word[1:],start=1))  # can you zip as well ?
assert double_count == 3
 
print("--- PART C: explain in your own words ---")
# C1. Why does  s = "abc"; s[0] = "x"  raise a TypeError? How do you get "xbc" anyway?
# my answer: since str are immutable so can't modify. need xbc do "x"=s[1:]
# C2. Why can s[2:100] never raise an IndexError while s[100] does? What is the length of s[a:b]
#     when both a and b are inside the string?
# my answer: since slicing handle gracefully internally by [;] this format so even indexoutof bound it peacefully returns "" but [idx] access direct memory object which is not there so . length = b-a
print("ALL CHECKS PASSED")




# ======================================================================
# String methods   [Phase 1 - Strings]
# ======================================================================
print("--- PART A: predict the output ---")
 
# A1
print("  hi  ".strip() + "|", "a,b,,c".split(","), "hello".find("z"))  # unlike .index() it safely handles
# my guess: hi|  ["a","b", ,"c"]   -1
 
# A2
print("banana".count("an"), "banana".replace("a", "o", 2), "banana".index("n"))
# my guess: 2 bonona 2
 
# A3
s = "hello"
s.upper()
print(s)
print("a-b-c".split("-", 1), "-".join(["x", "y", "z"]))
# my guess: HELLO [a,b-c] x-y-z
 
# A4
print("42".isdigit(), "-42".isdigit(), "4 2".isdigit(), "".isdigit())
# my guess: True  True False Flase
 
# A5
print("a b  c".split(), "a b  c".split(" "))
# my guess: ['a', 'b', 'c'] ['a', 'b', '', 'c']
 
print("--- PART B: code it ---")
 
# B1. Clean up an email typed by a person
raw = "  Alice.Smith@Example.COM \n"
clean = username = domain = None
clean = raw.strip().lower()
username = clean[:clean.find("@")]
domain = clean[clean.find("@")+1:]
assert clean == "alice.smith@example.com"
assert (username, domain) == ("alice.smith", "example.com")  # shorter : raw.split("@")
 
# B2. Fix the capitalisation of a name, then build its initials
name = "mARY jane watson"
proper = initials = None
start_of_word = True
f_str = ""
initials = ""
for idx,val in enumerate(name):
    if(start_of_word):
        f_str += val.upper()
        initials += val.upper()
    else:
        f_str += val.lower()
    if(val == " "):
        start_of_word = True
    else:
        start_of_word = False

proper = f_str
assert proper == "Mary Jane Watson" and initials == "MJW"  # shoter : name.title() returns str of each word has initial letter capital  and "".join(word[0] for word in proper.split())
 
# B3. Word statistics (longest = the FIRST longest word)
sentence = "the quick brown fox jumps over the lazy dog"
word_count = longest = the_count = None
word_count = len(sentence.split())
longest = max(sentence.split(),key=len)
the_count = sentence.split().count("the") # why this is wrong sum(word == "the" for word in sentence)
assert (word_count, longest, the_count) == (9, "quick", 2)
 
# B4. Keep only the digits of a phone number, then re-format it as 555-123-4567
phone = "(555) 123-4567"
digits = pretty = None
digits = ""
for char in phone:
    if(char.isdigit()):
        digits += char   # "".join(ch for ch in phone if ch.isdigit())

temp_1 = phone.replace('(',"")
temp_2 = temp_1.replace(')',"")
temp = temp_2.split()
pretty = "-".join(temp)   # try using slicing digits
assert digits == "5551234567" and pretty == "555-123-4567"
 
# B5. Allowed file types: .pdf, .png, .jpg (any letter case)
for filename, expected in [("report.pdf", True), ("photo.PNG", True), ("notes.txt", False), ("a.tar.gz", False)]:
    allowed = None
    allowed_set = {"pdf","png","jpg"}
    allowed = (True if filename[filename.find(".")+1:].lower() in allowed_set else False)  # filename.lower().endswith((".pdf",".png","jpg"))
    assert allowed == expected, filename
 
# B6. Parse one line of a simple price list: "name, quantity, price"
line = "apple, 3 ,1.25"
item = quantity = price = total = None
lines = line.split(",")
item=lines[0]
quantity = int(lines[1])
price = float(lines[2])
total = quantity*price
assert item == "apple" and quantity == 3 and price == 1.25
assert abs(total - 3.75) < 1e-9
 
# B7. Collapse messy spacing into single spaces
messy = "  too   many    spaces  "
tidy = None
stripped = messy.strip()
splitted = stripped.split()
tidy = " ".join(splitted)
assert tidy == "too many spaces"
 
# B8. Padding helpers
padded_left = padded_right = centered = zero_padded = None
padded_left = "item".ljust(8,".")
padded_right = "42".rjust(6," ")
centered = "hi".center(6,"*")
zero_padded = "42".zfill(5)
assert (padded_left, padded_right, centered, zero_padded) == ("item....", "    42", "**hi**", "00042")
 
print("--- PART C: explain in your own words ---")
# C1. Why does the line  s.upper()  on its own leave s unchanged? What fixes it?
# my answer: since strings are immutable so s.upper() return "HELLO" we dont stored or have label for that so s left same , need to catch upper_case = s.upper()
# C2. find vs index: what differs when the text is missing? split() vs split(" ") on "a  b"?
# my answer: find safe handles so give -1 when char is missing but index throw error ValueError , On "a  b", .split() groups consecutive whitespace into one separator -> ['a', 'b'], while .split(" ") splits on every single space and keeps the empty string between them -> ['a', '', 'b'].
print("ALL CHECKS PASSED")


 
 
# ======================================================================
# Lists: creation, indexing, slicing   [Phase 2 - Lists]
# ======================================================================
print("--- PART A: predict the output ---")
 
# A1
nums = [10, 20, 30, 40, 50]
print(nums[0], nums[-1], nums[1:3], nums[::-1], nums[::2])
# my guess: 10 50 [20,30] [ 50 , 40 , 30 , 20 , 10 ] [ 10,30,50 ]
 
# A2
a = [1, 2, 3]
b = a
b[0] = 99
print(a, b, a is b)
# my guess: [99,2,3]  [99,2,3]  True
 
# A3
a = [1, 2, 3]
c = a[:]
c[0] = 0
print(a, c, a is c, a == [1, 2, 3])
# my guess: [1,2,3] [0,2,3] False True
 
# A4
print(list("abc"), list(range(3)), list((1, 2)), len([]), [1, 2] + [3], [1, 2] * 2, 3 in [1, 2, 3])
# my guess: ["a","b","c"]  [0,1,2] [(1,2)] 0 err [[1,2],[1,2],[1,2]] True
 
# A5
nums = [1, 2, 3, 4, 5]
nums[1:3] = [9]
print(nums)
nums[::2] = [0, 0]
print(nums)
# my guess: [1,9,4,5] [0,9,0,5]  #list[start:stop] creates only read when it is in right side so when it is in left side it modifes in-place
 
print("--- PART B: code it ---")
 
# B1. Slice out pieces of a list of marks
marks = [72, 85, 90, 66, 78]
first = last = middle = backwards = every_other = None
first,*middle,last = marks
backwards = marks[::-1]
every_other = marks[::2]
assert (first, last, middle) == (72, 78, [85, 90, 66])     # Standard unpacking: exact 1-to-1 match (`a, b = [1, 2]`) || Extended unpacking: `*var` scoops all leftover items into a `list` (`first, *middle, last = [1, 2, 3, 4]`)
assert backwards == [78, 66, 90, 85, 72] and every_other == [72, 90, 78]  # *var always list
 
# B2. Swap the first and last items IN the list (no new list)
items = [1, 2, 3, 4]
items[0],items[-1]=items[-1],items[0]
assert items == [4, 2, 3, 1]
 
# B3. Basic numbers about a list (use sum, min, max, len and one loop)
values = [4, 8, 15, 16, 23, 42]
total = smallest = largest = average = even_count = None
total=sum(values)
smallest=min(values)
largest=max(values)
average=total/len(values)
even_count=sum(1 for val in values if val%2==0)
print(total, smallest, largest, average, even_count)
assert (total, smallest, largest, average, even_count) == (108, 4, 42, 18.0, 4)
 
# B4. Rotate a list left by k places (k may be bigger than the list)
for items, k, expected in [([1, 2, 3, 4, 5], 2, [3, 4, 5, 1, 2]), ([1, 2, 3], 0, [1, 2, 3]), ([1, 2, 3], 4, [2, 3, 1])]:
    rotated = None
    k = k%len(items)
    rotated = items[k:] + items[:k]
    print(rotated)
    assert rotated == expected
 
# B5. Aliases vs copies
original = [1, 2, 3]
copy_one = copy_two = alias = None
alias = original
copy_one = original[:]
copy_two = original[:]
copy_one[0] = 100
alias[1] = 200
assert original == [1, 200, 3]
assert copy_one == [100, 2, 3] and copy_two == [1, 2, 3]
 
# B6. Slice assignment can shrink or grow a list
letters = list("abcde")
letters[1:3] ="X"  # try insert letters[1:3] = "XY" like 
assert letters == ["a", "X", "d", "e"]
letters[1:2] = ["P","Q","R"]
assert letters == ["a", "P", "Q", "R", "d", "e"]
 
# B7. Count how many readings are higher than the reading before them
readings = [3, 5, 4, 6, 8, 7]
rises = sum(1 for idx,val in enumerate(readings[1:],start=1) if readings[idx-1]<readings[idx])
assert rises == 3
 
print("--- PART C: explain in your own words ---")
# C1. What is the difference between  b = a  and  b = a[:]  for a list a?
# Answer: `b = a` creates an alias (both names point to the exact same list object in memory),
# whereas `b = a[:]` creates a new shallow copy (modifying `b` does not mutate `a`).

# C2. What happens with a vs a[5:10] on a list of length 3? Why the difference?
# Answer: `a` tries to fetch a specific element and raises `IndexError`, whereas slicing `a[5:10]`
# safely clips out-of-range bounds to the list's end and returns an empty list `[]`.
print("ALL CHECKS PASSED")



# ======================================================================
# List methods: append, extend, insert   [Phase 2 - Lists]
# ======================================================================
print("--- PART A: predict the output ---")
 
# A1
a = [1]
a.append([2, 3])
print(a, len(a))
# my guess:[1,[2,3]] 3  # .apend(obj) obj = single object
 
# A2
a = [1]
a.extend([2, 3])
a.extend("hi")
print(a)
# my guess: [1,2,3,'h'.'i']  # loops through any iterable
 
# A3
a = [1, 2, 3]
r = a.append(4)
print(r, a)
# my guess: None [1,2,3,4]
 
# A4
a = [1, 2, 3]
a.insert(1, "x")
a.insert(100, "end")  # like slicing out-of-range handled and clips to end
a.insert(-1, "y")
print(a)
# my guess: [1,"x",2,3,"y","end"]
 
# A5
a = [1, 2]
b = a
a += [3]         # Mutates `a` IN-PLACE (acts like `a.extend([3])`)!
print(b)         # Output: [1, 2, 3]  (`b` sees the change because `a` and `b` share the list!)

a2 = [1, 2]
b2 = a2
a2 = a2 + [3]    # `+` creates a BRAND-NEW list `[1, 2, 3]` and rebinds `a2`, leaving `b2` on `[1, 2]`!
print(b2)        # Output: [1, 2]
 
print("--- PART B: code it ---")
 
# B1. Build the list of squares of 1..5 using a loop and append
squares = []
for i in range(1,6):
    squares.append(i ** 2)
assert squares == [1, 4, 9, 16, 25]
 
# B2. Join two lists: first as a NEW list, then IN PLACE
first = [1, 2]
second = [3, 4]
combined = first+second
first.extend(second)
assert combined == [1, 2, 3, 4] and first == [1, 2, 3, 4]
assert first == [1, 2, 3, 4] and second == [3, 4] and combined is not first
 
# B3. Insert a new number into an already-sorted list at the right place (no sorting!)
for base, new, expected in [([10, 20, 40, 50], 30, [10, 20, 30, 40, 50]), ([10, 20], 5, [5, 10, 20]), ([10, 20], 99, [10, 20, 99]), ([], 1, [1])]:
    ordered = base[:]
    for idx,val in enumerate(base):
        if(new <= val):
            ordered.insert(idx,new)
            break
    else:
        ordered.append(new)
    assert ordered == expected and base != ordered
 
# B4. Flatten a list of lists by one level
nested = [[1, 2], [3], [4, 5, 6]]
flat = [col for row in nested for col in row]  # for row in nested:  flat.extend(row)
assert flat == [1, 2, 3, 4, 5, 6]
 
# B5. Add to the front and to the middle of a queue
queue = [1, 2, 3]
queue.insert(0,0)
queue.insert(len(queue)//2,"mid")
assert queue == [0, 1, "mid", 2, 3]
 
# B6. Reverse a list using only insert (no slicing, no reverse())
source = [1, 2, 3]
reversed_list = []
for item in source:
    reversed_list.insert(0,item)
assert reversed_list == [3, 2, 1]
 
# B7. Running totals: [1, 2, 3, 4] -> [1, 3, 6, 10]
numbers = [1, 2, 3, 4]
running = []
running_sum = 0
for item in numbers:
    running.append(running_sum+item)
    running_sum += item
assert running == [1, 3, 6, 10]
 
print("--- PART C: explain in your own words ---")
# C1. append vs extend vs +=  : what does each do with the list ?
# Answer:
# - `a.append()` adds  as ONE single nested list item (`[1,]`).
# - `a.extend()` unpacks the list and adds each element individually in place (``).
# - `a +=` works just like `extend()`, mutating `a` in place by adding each element individually (``).

# C2. Why is  a = a.append(4)  a bug?
# Answer: Because `.append()` mutates the list in place and returns `None`, assigning `a = a.append(4)` overwrites `a` with `None` and destroys the reference to your list.

print("ALL CHECKS PASSED")


# ======================================================================
# List methods: remove, pop, del, clear   [Phase 2 - Lists]
# ======================================================================
print("--- PART A: predict the output ---")
 
# A1
a = [1, 2, 3, 2]
a.remove(2)
print(a)
# my guess: [1,3,2] # remove first occurence of value
 
# A2
a = [1, 2, 3, 4]
x = a.pop()  # default to -1   sine .remove() return Error
y = a.pop(0)
print(x, y, a)
# my guess: 4  1  [2,3]
 
# A3
a = [0, 1, 2, 3, 4, 5]
del a[1:3]  # mutates smae list
del a[-1]
print(a)
# my guess: [0, 3, 4] 
 
# A4
a = [1, 2, 3]
b = a
a.clear() # leaves []
print(b)
a = [1, 2, 3]
b = a
a = []
print(b)
# my guess: [] [1,2,3]
 
# A5 (a classic trap)
nums = [2, 4, 6, 1]
for n in nums:
    if n % 2 == 0:
        nums.remove(n)
print(nums)
# my guess: [4,1]
 
print("--- PART B: code it ---")
 
# B1. Remove EVERY "a" from the list
items = ["a", "b", "a", "c", "a"]
items = [x for x in items if x!="a"]
assert items == ["b", "c"]
 
# B2. A pile of plates: put 1, 2, 3 on top, then take them all off one by one
stack = []
for n in [1, 2, 3]:
    stack.append(n)
taken = []
while stack:
    taken.append(stack.pop())
assert taken == [3, 2, 1] and stack == []
 
# B3. Remove all even numbers IN PLACE without skipping anything
nums = [2, 4, 6, 1, 8, 3]
nums[:] = [i for i in nums if i%2 != 0]  # for in-place nums[:]
assert nums == [1, 3]
 
# B4. Remove duplicates but keep the first appearance order
items = [3, 1, 3, 2, 1]
unique=[]
for item in items:
    if(item not in unique):
        unique.append(item)
assert unique == [3, 1, 2]
 
# B5. Delete every second item (positions 0, 2, 4, ...) with ONE del statement
nums = list(range(10))
del nums[::2]
assert nums == [1, 3, 5, 7, 9]
 
# B6. Take the first person waiting in line, but do not crash when the line is empty
for line, expected_item, expected_rest in [([], None, []), (["Ann", "Bob"], "Ann", ["Bob"])]:
    person = line.pop(0) if len(line) != 0 else  None
    assert person == expected_item and line == expected_rest
 
# B7. Remove a name only if it is really there
names = ["x", "y"]
target = "y"
if target in names:
    names.remove(target)
assert names == ["x"]  # before removing need in check guard for confirm for item is there
 
print("--- PART C: explain in your own words ---")
# C1. remove vs pop vs del vs clear: how does each pick what to delete, and which returns it?
# Answer:
# - `.remove(val)`: picks by VALUE (deletes first match, raises ValueError if missing), returns None.
# - `.pop(idx=-1)`: picks by INDEX (defaults to last item, raises IndexError if out of range), and is the ONLY one that RETURNS the deleted item.
# - `del a[idx_or_slice]`: picks by INDEX or SLICE (raises IndexError if bad single index), statement—returns NOTHING.
# - `.clear()`: deletes ALL items in place (leaving []), returns None.

# C2. Why does removing items while looping over the same list skip items? Name two safe ways.
# Answer: Deleting an element shifts later elements LEFT into lower indices while the loop's internal index still moves forward (+1), skipping the element that shifted into the deleted slot.
# Two safe ways:
# 1. Filter into a new list (or assign back in place: `nums[:] = [x for x in nums if keep(x)]`).
# 2. Loop over a shallow copy (`for x in nums[:]:`) or in reverse (`for i in range(len(nums) - 1, -1, -1):`).
print("ALL CHECKS PASSED")


# ======================================================================
# Sorting, searching, copying lists   [Phase 2 - Lists]
# ======================================================================
import copy

print("--- PART A: predict the output ---")
 
# A1
a = [3, 1, 2]
b = sorted(a)
c = a.sort() # .sort() returns None
print(a, b, c)
# my guess: [3,1,2] [1,2,3] [1,2,3]  # sorted work on any iterables and brand new array but a.sort() inplace sort and c alias to it so a is c == True
 
# A2
words = ["banana", "apple", "Cherry"]
print(sorted(words), sorted(words, key=str.lower), sorted(words, key=len, reverse=True))
# my guess: [Cherry,"apple","banana"] ["apple","banana" , "Cheryy"] ["apple","banana" , "Cheryy"]# by defualt alphabet wise sort , words with lower letter sort first with alphabet wise , desc with length of word wise when ties alphabet wins
 
# A3
a = [[1, 2], [3]]
b = a[:]  # shallow copy b labels for first row a
b[0].append(99)
print(a)
c = copy.deepcopy(a)
c[0].append(7)
print(a, c)
# my guess: [[99,2],[3]] [[1,2],[3]]  [[7,2],[3]]
 
# A4
print([1, 2, 3].index(2), 5 in [1, 2], [1, 2, 2, 3].count(2))
# my guess: 1 False 2
 
# A5
print(sorted("hello"), max(["apple", "fig"], key=len), sorted([3, 1, 2], reverse=True), sorted([3, 1, 2]) == [1, 2, 3])
# my guess: ehllo "apple" [3,2,1] True  # sorted always return list
 
print("--- PART B: code it ---")
 
# B1. Three orderings of the same names
names = ["bob", "Alice", "carol", "Dave"]
ignoring_case = by_length = longest_first = None
ignoring_case = sorted(names,key=str.casefold)
by_length = sorted(names,key=len)
longest_first = sorted(names,key=len,reverse=True)
assert ignoring_case == ["Alice", "bob", "carol", "Dave"]
assert by_length == ["bob", "Dave", "Alice", "carol"]
assert longest_first == ["Alice", "carol", "Dave", "bob"]
assert names == ["bob", "Alice", "carol", "Dave"]
 
# B2. Linear search WITHOUT .index(): first position of target, or -1
for items, target, expected in [([5, 3, 8, 3], 3, 1), ([5, 3, 8], 9, -1), ([], 1, -1)]:
    position=-1
    for idx,val in enumerate(items):
        if(val==target):
            position=idx
            break
    assert position == expected
 
# B3. Binary search on a sorted list (halve the search range each time)
sorted_nums = [1, 3, 5, 7, 9, 11]
for target, expected in [(7, 3), (1, 0), (11, 5), (4, -1), (12, -1), (0, -1)]:
    found = -1
    start,end=0,len(sorted_nums)-1
    while(start<=end):
        mid = start + (end-start)//2
        if(sorted_nums[mid] == target):
            found=mid
            break
        elif(sorted_nums[mid]<target):
            start = mid+1
        else:
            end = mid-1
    assert found == expected, target
 
# B4. Median WITHOUT changing the original list
for values, expected in [([7, 1, 5, 3], 4.0), ([9, 2, 5], 5.0)]:
    before = values[:]
    cal_list = sorted(before)
    mid = len(cal_list)//2
    median = cal_list[mid] if len(cal_list)%2!=0 else (cal_list[mid-1]+cal_list[mid])/2
    assert median == expected and values == before
 
# B5. Shallow vs deep copies
original = [1, 2, 3]
copy_a = original.copy()
copy_b = original[:]
copy_c = list(original)

# TODO: your code here
original[0] = 100
assert copy_a == copy_b == copy_c == [1, 2, 3]
nested = [[1], [2]]
shallow = deep = None
shallow = nested[:]
deep = copy.deepcopy(nested)
nested[0].append(9)
assert shallow[0] == [1, 9]
assert deep[0] == [1]
 
# B6. Second largest DISTINCT value without sorting (None if there isn't one)
import heapq
for values, expected in [([5, 1, 9, 9, 3], 5), ([4, 4, 4], None), ([10, 20], 10)]:
    second = None
    set_values = set(values)
    if len(set_values) >= 2:
        second = heapq.nlargest(2, set_values)[1]
    assert second == expected
 
# B7. The three highest marks (duplicates allowed)
marks = [55, 91, 78, 91, 62, 85]
top_three = None
sorted_marks = sorted(marks,reverse=True)
top_three=sorted_marks[:3]
assert top_three == [91, 91, 85]
 
print("--- PART C: explain in your own words ---")
# C1. sort() vs sorted(): what does each return and what happens to the original?
# my answer: sort() modfies in-place reutrns None sorted() return brand new sorted array
# C2. When is a[:] a good enough copy and when do you need copy.deepcopy?
# my answer: in 2d array .copy() shallow copy of 1-level  not inner list copy happen in copy()
# C3. Binary search needs one condition. What, and why does it find items so much faster?
# my answer: mid , since binary search is on sorted array , so we reject range of left or right sequentially
print("ALL CHECKS PASSED")



# ======================================================================
# Tuples, immutability, unpacking   [Phase 3 - Tuples and Sets]
# ======================================================================
print("--- PART A: predict the output ---")
 
# A1
t = (1, 2, 3)
print(t[0], t[-1], t[1:], len(t))
# my guess: 1 3 (2,3) 3
 
# A2
print(type((1)), type((1,)), type(()))
# my guess: int list tuple
 
# A3
t = ([1, 2], 3)
t[0].append(99)
print(t)
# my guess: ([1,2,99],3) tuple can have reference of mutable
 
# A4
a, *rest = [1, 2, 3, 4]
first, *mid, last = "hello"
print(a, rest)
print(first, mid, last)
# my guess: 1 [2,3,4]  h ['e','l','l'] o
 
# A5
x, y = 1, 2
x, y = y, x + y
print(x, y)
# my guess: 2 3
 
# A6
print((1, 2) == (1, 2), (1, 2) < (1, 3), (1, 2, 3) < (1, 2), hash((1, 2)) == hash((1, 2)))
# my guess: True True False True
 
print("--- PART B: code it ---")
 
# B1. Unpack a point and find its distance from (0, 0)
point = (3, 4)
x1,y1 = point
distance = math.sqrt(((0-x1) ** 2)+((0-y1) ** 2))
# TODO: your code here
assert distance == 5.0
 
# B2. Walk along the number pattern 0,1,1,2,3,5,... for 10 steps using tuple swap
a, b = 0, 1
fibo = ()
for i in range(10):
    temp,b = b,a+b
    a,temp = temp,b
assert (a, b) == (55, 89)
 
# B3. Break 3725 seconds into hours, minutes, seconds with divmod
seconds = 3725
hours = minutes = secs = None
hours,temp = divmod(seconds,3600)
minutes,secs = divmod(temp,60)
assert (hours, minutes, secs) == (1, 2, 5)
 
# B4. Star-unpack a list of marks into best, middle, last
marks = [90, 80, 70, 60, 50]
best = middle = lowest = None
best,*middle,lowest = marks
assert (best, middle, lowest) == (90, [80, 70, 60], 50)
 
# B5. "Change" an immutable record by building a new one
person = ("Ann", 30, "Paris")
older = ()
list_for_tup=[]
for i in person:
    if i == 30:
        list_for_tup.append(int(i+1))
    else:
        list_for_tup.append(i)
older=tuple(list_for_tup)
assert older == ("Ann", 31, "Paris") and person == ("Ann", 30, "Paris") # can try slicing concatenation since slicing tuple always return tuple and wrap one value as tuple with tailing ,
 
# B6. Loop over pairs and unpack each one
pairs = [("a", 1), ("b", 2), ("c", 3)]
total = 0
letters = ""
for pair in pairs:
    total += int(pair[1:][0])
    letters += pair[:1][0]    # you can unpack each tuple directly inside the for header
assert total == 6 and letters == "abc"
 
# B7. Return two things at once as a tuple, then use tuple methods
data = [4, 9, 2, 7]
bounds = min(data),max(data)

assert bounds == (2, 9)
t = (1, 2, 2, 3)
assert t.count(2) == 2 and t.index(3) == 3
 
# B8. Tuples compare item by item, so a list of them sorts naturally
people = [(30, "Ann"), (25, "Cy"), (25, "Bob")]
ordered = sorted(people)
assert ordered == [(25, "Bob"), (25, "Cy"), (30, "Ann")]
 
print("--- PART C: explain in your own words ---")
# C1. A tuple is immutable, yet ([1, 2], 3) can still "change". Explain. Why can't it be a dict key?
# my answer: tuple can store reference of mutable. dict key means?
# C2. How do you write a one-item tuple? Give two situations where a tuple is better than a list.
# my answer: (2) - tuple is immutbale when immutbales need we cna use it 
print("ALL CHECKS PASSED")



# ======================================================================
# DAY 15 | Sets and unique elements   [Phase 3 - Tuples and Sets]
# ======================================================================
print("--- PART A: predict the output ---")
 
# A1
s = {1, 2, 2, 3, 3, 3}
print(len(s), 2 in s, sorted(s))
# my guess:3 True [1,2,3]  # sorted always returns list
 
# A2
print(type({}), type(set()), type({1}))
# my guess:dict set set ( as (1 int so {1} int need {1,} for set)
 
# A3
s = {1, 2}
s.add(2)
s.add(3)
s.discard(99)
s.remove(1)
print(sorted(s))
# my guess: [2,3] discard and remove delete specific item if item missing discard silently does nothing while remove throw keyerror
 
# A4
print(sorted(set("hello")), len(set([1, 1.0, True])))
# my guess: ['e','h','l','o']  1
 
# A5
print({1, 2, 3} == {3, 2, 1}, len(set()), bool(set()), {3, 1, 2} == [1, 2, 3])
# my guess: True 0 False False
 
print("--- PART B: code it ---")
 
# B1. How many different words, and what are they in alphabetical order?
words = ["a", "b", "a", "c", "b"]
unique_count = unique_sorted = None
unique_sorted = sorted(set(words))
unique_count = len(unique_sorted)
assert unique_count == 3 and unique_sorted == ["a", "b", "c"]
 
# B2. Remove duplicates but keep the original order (use a set to remember what you've seen)
items = [3, 1, 3, 2, 1]
result = []
seen_set = set()
for i in items:
    if i not in seen_set:
        seen_set.add(i)
        result.append(i)
assert result == [3, 1, 2]
 
# B3. Does the list contain any duplicate?
for nums, expected in [([1, 2, 3], False), ([1, 2, 2], True), ([], False)]:
    has_duplicate = (len(set(nums)) != len(nums))
    assert has_duplicate == expected
 
# B4. Manage a set of tags
tags = set()
tags.add("red")
tags.add("blue")
assert tags == {"red", "blue"} and len(tags) == 2
tags.remove("red")
assert tags == {"blue"}
 
# B5. How many different letters are in the text (ignore case, spaces, punctuation)?
text = "Hello World"
letters = set()
for char in text:
    if char.isalpha():
        letters.add(char)
assert len(letters) == 7
 
# B6. The first value that shows up a second time (None if all are different)
for nums, expected in [([3, 1, 4, 1, 5], 1), ([1, 2, 3], None), ([2, 2], 2)]:
    first_repeat = None
    seen_set=set()
    for i in nums:
        if i in seen_set:
            first_repeat = i
            break
        else:
            seen_set.add(i)
    assert first_repeat == expected
 
print("--- PART C: explain in your own words ---")
# C1. Why can't a list be put inside a set, and why can't you write s[0] for a set?
# my answer: list can be put inside set so list duplicates removed , since set using hash for find duplicates across all vlaues in set so access index gives hash of object
# C2. How do you make an EMPTY set? Why is  `x in my_set`  usually faster than  `x in my_list`?
# my answer: set() , set uses hash so lookup at o(1) bucket hashing internally
print("ALL CHECKS PASSED")


# ======================================================================
# Set operations: union, intersection, difference   [Phase 3 - Tuples and Sets]
# ======================================================================
print("--- PART A: predict the output ---")
 
# A1
a = {1, 2, 3}
b = {3, 4}
print(sorted(a | b), sorted(a & b), sorted(a - b), sorted(b - a), sorted(a ^ b))
# my guess: [1,2,3,4] [3] [1,2] [4] [1,2,4]
 
# A2
print({1, 2}.issubset({1, 2, 3}), {1, 2, 3}.issuperset({4}), {1, 2}.isdisjoint({3}))
# my guess: True False True
 
# A3
a = {1, 2}
a |= {5}
a -= {1}
print(sorted(a))
print(sorted(a.union([7, 8])))
# my guess:[2,5] [2,5,7,8]
 
# A4
print({1, 2} < {1, 2, 3}, {1, 2} < {1, 2}, {1, 2} <= {1, 2})
# my guess: True False True
 
print("--- PART B: code it ---")
 
# B1. Two clubs
chess = {"Ann", "Bob", "Cy"}
music = {"Bob", "Dee", "Eve"}
either = both = only_chess = exactly_one = None
either = chess | music
both = chess & music
only_chess = chess - music
exactly_one = either - both
assert len(either) == 5 and both == {"Bob"}
assert only_chess == {"Ann", "Cy"} and exactly_one == {"Ann", "Cy", "Dee", "Eve"}
 
# B2. Friend suggestions: friends of Bob that Ann does not know yet (and not Ann herself)
ann_friends = {"Bob", "Cy", "Dee"}
bob_friends = {"Ann", "Cy", "Eve"}
mutual = suggestions = None
mutual = ann_friends & bob_friends
ann_f = ann_friends - {"Bob"} - mutual
bob_f = bob_friends - {"Ann"} - mutual
suggestions = bob_f
assert mutual == {"Cy"} and suggestions == {"Eve"}
 
# B3. Shopping check
required = {"milk", "eggs", "bread", "butter"}
have = {"eggs", "bread", "jam"}
to_buy = extra = ready = None
both = required & have
to_buy = required - both
extra = have - both
ready = False # try subset
assert to_buy == {"milk", "butter"} and extra == {"jam"} and ready is False
 
# B4. Pangram: does the text use every letter a-z at least once?
alphabet = set("abcdefghijklmnopqrstuvwxyz")
for text, expected in [("The quick brown fox jumps over the lazy dog", True), ("Hello world", False)]:
    is_pangram = None
    pangram = set()
    for char in text:
        if char.isalpha():
            pangram.add(char.lower())
    is_pangram = len(pangram) == len(alphabet)
    assert is_pangram == expected  # is_pangram = alphabet <= set(text.lower())
 
# B5. Similarity of two sets = (size of overlap) / (size of everything combined); 0.0 if both empty
for a, b, expected in [({1, 2, 3, 4}, {3, 4, 5, 6}, 1 / 3), (set(), set(), 0.0), ({1, 2}, {1, 2}, 1.0)]:
    similarity = None
    union = a | b
    both = a & b
    similarity = len(both)/len(union) if union else 0.0
    assert abs(similarity - expected) < 1e-9
 
# B6. What changed in a folder between two days?
yesterday = {"a.txt", "b.txt", "c.txt"}
today = {"b.txt", "c.txt", "d.txt"}
added = removed = unchanged = None
unchanged = yesterday & today
removed = yesterday - today
added = today - yesterday
assert added == {"d.txt"} and removed == {"a.txt"} and unchanged == {"b.txt", "c.txt"}
 
# B7. How many DIFFERENT vowels does each word contain?
for word, expected in [("education", 5), ("rhythm", 0), ("banana", 1)]:
    distinct_vowels = 0
    vowels = {'a','e','i','o','u'}
    seen_set=set()
    for char in word:
        if char in vowels and char not in seen_set:
            seen_set.add(char)
            distinct_vowels+=1
    assert distinct_vowels == expected
 
print("--- PART C: explain in your own words ---")
# C1. Why does  {1} | [2]  fail but  {1}.union([2])  work?
# my answer: | expects both side same class but union accept any iterables
# C2. Is A - B the same as B - A? When would you use ^ (symmetric difference)?
# my answer: no , A-B gives extra elements hwich is not in B exclude common while B-A vice versa , ^ either but not both
print("ALL CHECKS PASSED")



# ======================================================================
# Dictionaries: keys, values, items   [Phase 4 - Dictionaries]
# ======================================================================
print("--- PART A: predict the output ---")
 
# A1
d = {"a": 1, "b": 2}
print(d["a"], len(d), list(d), list(d.values()), list(d.items()))
# my guess: 1 2 ??? [1,2] [["a','b"],[1,2]]
 
# A2
d = {"a": 1, "a": 2}
print(d, len(d))
# my guess:{"a":2} 1 value only updated
 
# A3
print("a" in {"a": 1}, 1 in {"a": 1}, 1 in {"a": 1}.values())
# my guess: True Flase True
 
# A4
d = {"a": 1}
keys_view = d.keys()
d["b"] = 2
print(list(keys_view))
# my guess: NOkey Err ["a"]
 
# A5
print({True: "x", 1: "y", 1.0: "z"})
# my guess: {1.0:"z"} sincxe true == 1 == 1.0
 
print("--- PART B: code it ---")
 
# B1. Turn two matching lists into a dictionary name -> age
names = ["Ann", "Bob", "Cy"]
ages = [30, 25, 41]
people = {}
for key,value in zip(names,ages):
    people[key] = value
assert people == {"Ann": 30, "Bob": 25, "Cy": 41} # dict(zip()) ???
 
# B2. Count how many times each word appears
text = "to be or not to be"
counts = {}
for char in text.split(" "):
    counts[char] = counts.get(char,0)+1
assert counts == {"to": 2, "be": 2, "or": 1, "not": 1}
 
# B3. Swap keys and values
original = {"a": 1, "b": 2, "c": 3}
swapped = {}
for key,value in zip(original.keys(),original.values()):
    swapped[value] = key
assert swapped == {1: "a", 2: "b", 3: "c"}
 
# B4. Total price and the most expensive item
prices = {"apple": 1.2, "pear": 0.8, "kiwi": 2.5}
total = sum(prices.values())
priciest = max(prices,key=prices.get)
assert abs(total - 4.5) < 1e-9 and priciest == "kiwi"
 
# B5. Make display lines like "apple=1.2" in the dictionary's order
lines = []
dicts={}
dicts|= {"apple":1.2}
dicts|= {"pear":0.8}
dicts|= {"kiwi":2.5}
for k,v in dicts.items():
    lines.append(f"{k}={v}")
assert lines == ["apple=1.2", "pear=0.8", "kiwi=2.5"]
 
# B6. Three views of a dictionary
d = {"x": 10, "y": 20}
keys_list = values_list = items_list = value_total = None
keys_list = list(d.keys())
values_list = list(d.values())
items_list = list(d.items())
value_total = sum(d.values())
assert keys_list == ["x", "y"] and values_list == [10, 20]
assert items_list == [("x", 10), ("y", 20)] and value_total == 30
 
# B7. Parse "a=1;b=2;c=3" into {"a": 1, "b": 2, "c": 3}
text = "a=1;b=2;c=3"
parsed = {}
text =text.replace("=",":")
list_wrds = text.split(";")
keys=[]
values=[]
for i in list_wrds:
    arr = i.split(":")
    keys.append(arr[0])
    values.append(int(arr[1]))
parsed = dict(zip(keys,values))
assert parsed == {"a": 1, "b": 2, "c": 3}
 
print("--- PART C: explain in your own words ---")
# C1. What kinds of values may be dict keys? Why not a list?
# my answer: immutables dtypes only list is mutbales once mdofies chanegs hash
# C2. Do dicts keep insertion order? Do `==` comparisons care about order? Are keys() views copies?
# my answer: no ??? yeys .keys() only view
print("ALL CHECKS PASSED")



# ======================================================================
# Dictionary updates, deletion, lookup   [Phase 4 - Dictionaries]
# ======================================================================
print("--- PART A: predict the output ---")
 
# A1
d = {"a": 1}
print(d.get("a"), d.get("z"), d.get("z", 0))
# my guess: 1 None 0
 
# A2
d = {"a": 1, "b": 2}
d.update({"b": 20, "c": 3})
print(d)
print({"a": 1} | {"a": 2, "b": 3})
# my guess: {"a":1, "b": 20, "c": 3} {"a": 2, "b": 3}
 
# A3
d = {"a": 1, "b": 2, "c": 3}
x = d.pop("a")
y = d.pop("zz", None)
z = d.popitem()
print(x, y, z, d)
# my guess:1 None ("c":3) {"b":2}
 
# A4
d = {}
print(d.setdefault("k", []), d)
d.setdefault("k", [5])
print(d)
# my guess: [] {"k",[]} {"k",[5]} setdefault does not overwrite or update
 
# A5
d1 = {"a": 1}
d2 = d1
d2["b"] = 2
d3 = d1.copy()
d3["c"] = 3
print(d1, d3)
# my guess:{"a": 1,"b": 2} {"a": 1,"b": 2,"c":3} .copy() is brand new
 
print("--- PART B: code it ---")
 
# B1. Count letters using .get with a default
word = "banana"
letter_counts = {}
for char in word:
    letter_counts[char] = letter_counts.get(char,0)+1
assert letter_counts == {"b": 1, "a": 3, "n": 2}
 
# B2. Settings: start from the defaults, override with the user's choices, keep defaults untouched
defaults = {"theme": "light", "font": 12, "lang": "en"}
chosen = {"theme": "dark"}
final = None
final = defaults.copy()
final["theme"] = "dark"
assert final == {"theme": "dark", "font": 12, "lang": "en"}  # merge operator ?
assert defaults == {"theme": "light", "font": 12, "lang": "en"}
 
# B3. Delete every entry whose value is None (careful: don't change the dict while looping over it)
data = {"a": 1, "b": None, "c": 3, "d": None}
keys_to_remove = [ k for k,v in data.items() if v is None]
for key in keys_to_remove:
    data.pop(key)
assert data == {"a": 1, "c": 3}
 
# B4. Shop stock: subtract each order; remove an item completely when it reaches 0
stock = {"apple": 5, "pear": 2}
orders = [["apple", 3], ["pear", 2]]
for order in orders:
    val = order[1]
    temp = stock.get(order[0])-val
    if temp == 0:
        del stock[order[0]]
    else:
        stock[order[0]] = temp
assert stock == {"apple": 2}
 
# B5. Safe lookup inside a dictionary that may be missing parts
user = {"name": "Ann", "address": {"city": "Paris"}}
city = phone = None
inner_dict = user.get("address",{})
city = inner_dict["city"] if "city" in inner_dict else "unknown"
phone = inner_dict["phone"] if "phone" in inner_dict else "unknown"
assert city == "Paris" and phone == "unknown"  # none handlers user.get("address") or {}
 
# B6. Remove from a cart without ever crashing
cart = {"apple": 2}
removed_first = removed_again = None
removed_first = cart.pop("apple",0)
removed_again = cart.pop("apple",0)
assert removed_first == 2 and removed_again == 0 and cart == {}
 
# B7. Group words by their length using setdefault
words = ["hi", "yo", "sun", "cat", "tree"]
groups = {}
for word in words:
    keys = len(word)
    groups.setdefault(keys,list())
    groups[keys] = groups.get(keys,[]).append(word)
assert groups == {2: ["hi", "yo"], 3: ["sun", "cat"], 4: ["tree"]}
 
print("--- PART C: explain in your own words ---")
# C1. Compare d[k], d.get(k), `k in d`, and d.setdefault(k, v) when k is missing.
# my answer: [k] keymissinerr when keys missing .get(k) return None no error check keys is in d , return v
# C2. Why does "dictionary changed size during iteration" happen, and what is the safe pattern?
# my answer: while iterating , dict size hashes chnages , safe is iterating keys use del 
print("ALL CHECKS PASSED")


# ======================================================================
# Nested data structures   [Phase 4 - Dictionaries]
# ======================================================================
import copy
print("--- PART A: predict the output ---")
 
# A1
data = {"a": [1, 2, {"b": (3, 4)}]}
print(data["a"][2]["b"][1], len(data["a"]))
# my guess: 4 3
 
# A2
grid = [[0] * 2] * 2
grid[0][0] = 1
print(grid)
good = []
for _ in range(2):
    good.append([0] * 2)
good[0][0] = 1
print(good)
# my guess: [[1,0],[1,0]]  [[1,0],[0,0]]
 
# A3
d = {"x": [1]}
e = d.copy()
e["x"].append(2)
print(d)
f = copy.deepcopy(d)
f["x"].append(3)
print(d)
# my guess: {"x": [1]} {"x": [1]} since copy and deepcopy for 1d is just brand new
 
# A4
records = [{"n": "A", "s": [1, 2]}, {"n": "B", "s": []}]
print(records[0]["s"][-1], len(records[1]["s"]), records[1].get("t"))
# my guess: 2 0 None
 
print("--- PART B: code it ---")
 
# B1. Build a correct 3x3 grid of zeros, set the centre to 5, then transpose another grid
grid = []
for _ in range(3):
    grid.append([0]*3)
grid[1][1]=5
assert grid == [[0, 0, 0], [0, 5, 0], [0, 0, 0]]
matrix = [[1, 2, 3], [4, 5, 6]]
transposed = [list(col) for col in (zip(*matrix))]
assert transposed == [[1, 4], [2, 5], [3, 6]]
 
# B2. Add up every number in a list of lists, and also flatten it
nested = [[1, 2], [3, 4, 5], [6]]
grand_total = 0
flat = [x for row in nested for x in row]
grand_total = sum(flat)
assert grand_total == 21 and flat == [1, 2, 3, 4, 5, 6]
 
# B3. Group words by first letter -> dict of lists
words = ["apple", "avocado", "banana", "blueberry", "cherry"]
groups = {}
for word in words:
    groups.setdefault(word[0],[]).append(word)
assert groups == {"a": ["apple", "avocado"], "b": ["banana", "blueberry"], "c": ["cherry"]}
 
# B4. Average mark per student (0.0 if no marks yet) and the student with the best average
students = [
    {"name": "Ann", "marks": [90, 80]},
    {"name": "Bob", "marks": [70, 60, 50]},
    {"name": "Cy", "marks": []},
]
averages = {}
best = None
for student in students:
    if("name" in student):
        averages.setdefault(student.get("name"),0.0)
    if("marks" in student and len(student.get("marks")) > 0):  # truthiness works here ?
        averages[student.get("name")] = sum(student.get("marks"))/len(student.get("marks"))
best = max(averages,key=averages.get)
assert averages == {"Ann": 85.0, "Bob": 60.0, "Cy": 0.0} and best == "Ann"
 
# B5. A tiny contact book: dict of dicts
contacts = {"ann": {"phone": "111", "tags": ["friend"]}}
contacts |= {"bob": {"tags": []}}
values = contacts.get("ann")
values_1 = values.setdefault("tags").append("work")
assert contacts == {"ann": {"phone": "111", "tags": ["friend", "work"]}, "bob": {"tags": []}}
 
# B6. Copies of nested data
from copy import deepcopy
config = {"servers": [{"host": "a", "ports": [80]}]}
backup = shallow = None
backup = copy.deepcopy(config)
shallow = config.copy()
config["servers"][0]["ports"].append(443)
shallow["servers"][0]["host"] = "z"
assert backup["servers"][0] == {"host": "a", "ports": [80]}
assert config["servers"][0] == {"host": "z", "ports": [80, 443]}
 
# B7. Count all items in a dict of lists, and list the non-empty categories alphabetically
shelves = {"fruit": ["apple", "pear"], "veg": ["kale"], "dairy": []}
item_total = 0
non_empty = []
for k,v in shelves.items():
    if v:
        non_empty.append(k)
        item_total += len(v)
assert item_total == 3 and non_empty == ["fruit", "veg"]
 
print("--- PART C: explain in your own words ---")
# C1. Why does [[0] * 2] * 2 give two rows that change together?
# my answer: since it creates shallow copies
# C2. d.copy() / a[:] vs deepcopy for nested data: what exactly is shared after a shallow copy?
# my answer: d.copy() / a[:] - shallow copy , memory of row's address shared
print("ALL CHECKS PASSED")

"""


# ======================================================================
# Data structures practice checkpoint   [Phase 5 - Checkpoint]
# ======================================================================
print("--- PART A: mixed predictions ---")
 
# A1
a = [1, 2, 3]
b = (1, 2, 3)
s = {1, 2, 3}
d = {1: 2, 3: 4}
print(a == list(b), set(a) == s, list(d) == [1, 3])
# my guess:True True True
 
# A2
data = {"k": [1, 2]}
x = data["k"]
x.append(3)
print(data, len(x))
# my guess:{"k": [1, 2,3]} 3
 
# A3
print(sorted({3: "c", 1: "a", 2: "b"}), sorted({3: "c", 1: "a"}.values()))
# my guess: [1,2,3]  ["a","c"]
 
# A4
counts = {}
for w in "a b a c b a".split():
    counts[w] = counts.get(w, 0) + 1
print(counts)
# my guess:{"a":3,"b":2,"c":1}
 
# A5
print({1, 2} | {2, 3}, [1, 2] + [2, 3], (1, 2) + (2, 3))
# my guess: {1,2,3} [1,2,2,3] (1,2,2,3)
 
# A6
t = (1, [2])
t[1].append(3)
print(t, hash((1, 2)) == hash((1, 2)))
# my guess: (1,[1,2]) False
 
print("--- PART B: mini projects ---")
 
# P1. Text analyser. Lowercase the paragraph, treat . ! , ? as spaces, then split into words.
paragraph = "The cat sat. The dog sat! A cat and a dog met the end."

cleaned = paragraph.lower()
for ch in ".!,?":
    cleaned = cleaned.replace(ch, " ")

words = cleaned.split()

word_counts = {}
for word in words:
    word_counts[word] = word_counts.get(word, 0) + 1

total_words = len(words)
unique_words = len(word_counts)
longest_word = max(words, key=len)
most_common = max(word_counts, key=word_counts.get)
appear_once = sorted(w for w, count in word_counts.items() if count == 1)

assert total_words == 14 and unique_words == 8
assert word_counts == {"the": 3, "cat": 2, "sat": 2, "dog": 2, "a": 2, "and": 1, "met": 1, "end": 1}
assert longest_word == "the" and most_common == "the"
assert appear_once == ["and", "end", "met"]

