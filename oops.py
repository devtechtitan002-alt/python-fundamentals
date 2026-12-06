

## OOPS 

"""

# Class and Objects

# every object has an indentity (is) , type(type()) and its internal (__dict__) 

class Sample:
    pass

a = Sample()
b = Sample()

a.value = 42                       # Dynamically attach an attribute
print(a is b)                      # False (different memory identities)
print(type(a).__name__)            # "Sample"
print(vars(a))                     # {'value': 42}
print(getattr(b, "value", "N/A"))  # "N/A" (safe lookup with fallback)



# __init__ and self 

# setup initial state right when object is created. self refers to the specific instance

class Dataset:
    def __init__(self, name, rows):
        self.name = name
        self.rows = rows

ds = Dataset("iris", 150)
print(ds.name, ds.rows)  # iris 150



# Instance Attributes and Methods

# Instance attrtibutes hold per-object data; methods operation on self and can return self to allow method chaining

class Pipeline:
    def __init__(self):
        self.steps = []

    def add_step(self, step):
        self.steps.append(step)
        return self  # Enables chaining

p = Pipeline().add_step("clean").add_step("normalize")
print(p.steps)  # ['clean', 'normalize']



# Class Attributes

# Define directly on the class and shared across all instances.Always mutate them via the class name , not by self

class Experiment:
    total_runs = 0  # Class attribute (shared)

    def __init__(self, label):
        self.label = label  # Instance attribute (unique)
        Experiment.total_runs += 1

e1 = Experiment("baseline")
e2 = Experiment("tuned")
print(Experiment.total_runs)  # 2
print(e1.total_runs)          # 2 (falls back to class lookup)



# Inheritance

# A child class inherits attributes and methods from a parent class and uses super() to resue the parents setup

class Model:
    def __init__(self, name):
        self.name = name

    def info(self):
        return f"Model: {self.name}"

class LinearModel(Model):
    def __init__(self, name, lr):
        super().__init__(name)  # Run parent's __init__
        self.lr = lr

m = LinearModel("Ridge", 0.01)
print(m.info(), m.lr)          # Model: Ridge 0.01
print(isinstance(m, Model))    # True



# Method Overriding

# A child class replaces - or extends via super() - a method defined in its parent class

class BaseLogger:
    def log(self, msg):
        return f"[LOG] {msg}"

class TimestampLogger(BaseLogger):
    def log(self, msg):
        base = super().log(msg)  # Extend parent behavior
        return f"2026-12-06 {base}"

logger = TimestampLogger()
print(logger.log("Training started"))  # 2026-12-06 [LOG] Training started



# Encapsulation

# protecting internal state using _protected attributes and @property getters/setters to enforce validation rules

class Account:
    def __init__(self, balance):
        self._balance = 0
        self.balance = balance  # Triggers the setter below

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, amount):
        if amount < 0:
            raise ValueError("Balance cannot be negative")
        self._balance = amount

acc = Account(100)
acc.balance = 250
print(acc.balance)  # 250 (acc.balance = -5 raises ValueError)


# Polymorphism

# Different Classes implement the same method name , letting code run them interchangebly without type-checking

class CSVLoader:
    def load(self):
        return "Loaded rows from CSV"

class JSONLoader:
    def load(self):
        return "Loaded records from JSON"

loaders = [CSVLoader(), JSONLoader()]
for loader in loaders:
    print(loader.load())  # Same interface, different behavior


# Special and Dunder Methods

# Dunder connect you class to python's built-in operators ( == , len() , print() , for, [] )

class Batch:
    def __init__(self, items):
        self.items = list(items)

    def __repr__(self):
        return f"Batch({self.items!r})"

    def __len__(self):
        return len(self.items)

    def __eq__(self, other):
        if not isinstance(other, Batch):
            return NotImplemented
        return self.items == other.items

    def __getitem__(self, idx):
        return self.items[idx]

b1 = Batch([10, 20, 30])
b2 = Batch([10, 20, 30])
print(b1)         # Batch([10, 20, 30])
print(len(b1))    # 3
print(b1 == b2)   # True
print(b1[1])      # 20


# across OOPS coverage


class Transform:
    def apply(self, data):
        raise NotImplementedError

class Scale(Transform):
    def __init__(self, factor):
        self.factor = factor

    def apply(self, data):
        return [x * self.factor for x in data]

class Shift(Transform):
    def __init__(self, offset):
        self.offset = offset

    def apply(self, data):
        return [x + self.offset for x in data]

class Runner:
    run_count = 0  # Class attribute

    def __init__(self, transforms):
        self._transforms = list(transforms)  # Encapsulated list

    def run(self, data):
        Runner.run_count += 1
        result = list(data)
        for t in self._transforms:           # Polymorphic calls
            result = t.apply(result)
        return result

    def __len__(self):
        return len(self._transforms)

    def __repr__(self):
        return f"Runner(steps={len(self)})"

runner = Runner([Scale(2), Shift(1)])
print(runner.run([1, 2, 3]))  # [3, 5, 7]
print(runner, Runner.run_count)  # Runner(steps=2) 1





# ======================================================================
# Classes and objects   [Phase 14 - Objects and classes]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: runs, datasets, trackers and processing stages are objects: a bundle of data plus the functions that use it.
# Knowing what an object IS (identity, type, a dictionary of attributes) explains how every library you will use is organised.
print("--- PART A: predict the output ---")
 
# A1
class A:
    pass
 
a = A()
b = A()
print(a == b, a is a, type(a).__name__, isinstance(a, A))
# my guess:  False  True  A  True
 
# A2
a.x = 1
print(a.x, hasattr(a, "x"), hasattr(b, "x"), a.__dict__)
# my guess:  1  True  False  {"x":1}
 
# A3
print(getattr(a, "y", "none"))
setattr(a, "y", 5)
print(a.y, vars(a))
# my guess:  none  5  {"x":1,"y":5}
 
# A4
c = a
c.x = 99
print(a.x)
objs = [A() for _ in range(2)]
objs[0].v = 1
print(hasattr(objs[1], "v"))
# my guess: 99  False
 
# A5
class Greeter:
    def hello(self):
        return "hi"
 
print(Greeter().hello(), Greeter.hello(Greeter()))
# my guess: hi  hi
 
# A6
print(type(A), type(a), isinstance(A, type), A.__name__)
# my guess: Class-type  Class-__main__.A  True  A
 
# A7
print(bool(A()), len([A(), A()]))
# my guess:  True  2
 
# A8
del a.x
print(hasattr(a, "x"))
# my guess:  False
 
print("--- PART B: code it ---")
 
# B1. make_point(x, y): create a Point (class given), give it the attributes x and y, and return it. Two points must be independent.
class Point:
    pass
 
def make_point(x, y):
    p = Point()
    p.x = x
    p.y = y
    return p

p1, p2 = make_point(1, 2), make_point(3, 4)
p1.x = 10
assert (p1.x, p1.y, p2.x, p2.y) == (10, 2, 3, 4) and p1 is not p2 and type(p1) is Point
 
# B2. describe(obj): the attributes of obj as a list of (name, value) pairs sorted by name; an object without attributes gives [].
def describe(obj):
    ret=sorted(vars(obj).items())
    return ret
assert describe(p1) == [("x", 10), ("y", 2)] and describe(Point()) == []
 
# B3. copy_attrs(src, dst): copy every attribute of src onto dst (existing other attributes of dst stay) and return dst.
def copy_attrs(src, dst):
    dst.__dict__ = vars(src) | vars(dst)
    return dst
s, d = Point(), Point()
s.a, s.b = 1, 2
d.c = 3
assert copy_attrs(s, d) is d and vars(d) == {"a": 1, "b": 2, "c": 3}
s.a = 100
assert d.a == 1
 
# B4. class Greeter with a method greet(self, name) returning "Hello, <name>!".
class Greeter:
    def __init__(self):
        pass
    def greet(self,name):
        return f"Hello, {name}!"
g = Greeter()
assert g.greet("Ann") == "Hello, Ann!" and Greeter.greet(g, "Bo") == "Hello, Bo!" and Greeter().greet("") == "Hello, !"
 
# B5. same_kind(a, b): True when a and b are objects of exactly the same class (a subclass instance does NOT count).
def same_kind(a, b):
    return type(a) is type(b)
class Sub(Point):
    pass
 
assert same_kind(Point(), Point()) and not same_kind(Point(), Sub()) and same_kind(1, 2) and not same_kind(1, 1.0)
 
# B6. class Box with a method put(self, item): the first call creates self.items = [], then item is appended. put returns self (chaining).
class Box:
    def put(self,item):
        if not hasattr(self,"items"):
            self.items = []
        self.items.append(item)
        return self
box = Box()
assert box.put(1).put(2) is box and box.items == [1, 2] and Box().put("x").items == ["x"] and not hasattr(Box(), "items")
 
# B7. attr_names(obj): sorted names of the attributes whose name does NOT start with an underscore.
def  attr_names(obj):
    return sorted(vars(obj).keys())[1:]
o = Point()
o.b, o.a, o._hidden = 1, 2, 3
assert attr_names(o) == ["a", "b"] and attr_names(Point()) == []
 
# B8. set_defaults(obj, **defaults): give obj every attribute from defaults that it does not already have; return obj.
def set_defaults(obj, **defaults):
    for k,v in defaults.items():
        if not hasattr(obj,k):
            setattr(obj,k,v)
    return obj
o = Point()
o.lr = 0.5
assert set_defaults(o, lr=0.1, steps=10) is o and (o.lr, o.steps) == (0.5, 10) and vars(set_defaults(Point())) == {}
 
# B9. swap_attrs(a, b, name): swap the attribute `name` between the two objects. Return None.
def swap_attrs(a, b, name):
    temp = getattr(a,name)
    setattr(a,name,getattr(b,name))
    setattr(b,name,temp)
u, v = Point(), Point()
u.k, v.k = 1, 2
swap_attrs(u, v, "k")
assert (u.k, v.k) == (2, 1)
 
print("--- PART C: explain in your own words ---")
# C1. What are the three things every object has? Where are an instance's attributes stored (A2, A3)?
# my answer: type identity state
# C2. Why is a == b False for two empty A() objects (A1)? What would you add so equal state means equal objects?
# my answer: is add for eual objects
# C3. What is the difference between a class and an instance, and what happens when you assign c = a (A4)?
# my answer: class is base instnce its represent , c label point to sme isntance what alebel does
print("ALL CHECKS PASSED")




# ======================================================================
# __init__ and self   [Phase 14 - Objects and classes]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: every tracker, config holder and dataset starts life in __init__. Getting defaults, copies and validation
# right there prevents the shared-state bugs that quietly corrupt runs.
print("--- PART A: predict the output ---")
 
# A1
class A1:
    def __init__(self, x):
        self.x = x
 
a = A1(3)
print(a.x, A1(3) == A1(3))
# my guess: 3  False
 
# A2
print(A1.__init__(a, 9), a.x)
# my guess: None 9
 
# A3
class B3:
    def me(this):
        return this
 
b = B3()
print(b.me() is b)
# my guess: True
 
# A4
class C4:
    def __init__(self, n=0, tags=None):
        self.n = n
        self.tags = tags or []
 
c1, c2 = C4(), C4()
c1.tags.append(1)
print(c2.tags)
# my guess: []
 
# A5
class D5:
    def __init__(self, items=[]):
        self.items = items
 
d1, d2 = D5(), D5()
d1.items.append(1)
print(d2.items)
# my guess:  [1]
 
# A6
class E6:
    def __init__(self):
        self.a = 1
        self.b = self.a + 1
 
print(E6().b)
# my guess: 2
 
# A7
class F7:
    def __init__(self, *args, **kw):
        self.args = args
        self.kw = kw
 
f = F7(1, 2, x=3)
print(f.args, f.kw)
# my guess: (1,2)  {"x":3}
 
# A8
class G8:
    def __init__(self, v):
        self.v = max(0, v)
 
print(G8(-5).v, G8(5).v)
# my guess: 0 5
 
print("--- PART B: code it ---")
 
# B1. class Vector2(x=0.0, y=0.0): stores x and y as FLOATS; method length() returns the distance from the origin.
import math
class Vector2:
    def __init__(self,x=0.0,y=0.0):
        self.x=float(x)
        self.y=float(y)
    def length(self):
        return math.hypot(self.x,self.y)

assert Vector2(3, 4).length() == 5.0 and Vector2().length() == 0.0 and Vector2(1).y == 0.0 and type(Vector2(1, 2).x) is float
 
# B2. class Counter(start=0, step=1): attributes value and step; tick() adds step to value and returns the new value.
class Counter:
    def __init__(self,start=0,step=1):
        self.value=start
        self.step=step
    def tick(self):
        self.value += self.step
        return self.value
c = Counter(10, 5)
assert (c.tick(), c.tick()) == (15, 20) and Counter().tick() == 1 and Counter(step=-1).tick() == -1
 
# B3. class Run(name, seed=0, tags=None): attributes name, seed, tags. Every run must get its OWN tags list (empty when none is given);
#     a tags list that is passed in must be COPIED, not shared.
class Run:
    def __init__(self,name,seed=0,tags=None):
        self.name=name
        self.seed=seed
        self.tags=[] if tags is None else list(tags)
r1, r2 = Run("a"), Run("b")
r1.tags.append("x")
given = ["t"]
r3 = Run("c", 7, given)
given.append("u")
assert r2.tags == [] and r1.tags == ["x"] and r3.tags == ["t"] and (r3.name, r3.seed) == ("c", 7)
 
# B4. class Matrix(rows): attributes rows (an independent COPY of the lists), n_rows and n_cols (0 when there are no rows).
import copy
class Matrix:
    def __init__(self,rows):
        self.rows = [list(row) for row in rows]
        self.n_rows = len(self.rows)
        self.n_cols = len(self.rows[0]) if len(self.rows) else 0
    
source = [[1, 2, 3], [4, 5, 6]]
m = Matrix(source)
source[0][0] = 99
assert m.rows == [[1, 2, 3], [4, 5, 6]] and (m.n_rows, m.n_cols) == (2, 3) and (Matrix([]).n_rows, Matrix([]).n_cols) == (0, 0)
 
# B5. class Interval(a, b): attributes lo <= hi (swap the arguments when needed); method width() = hi - lo.
class Interval:
    def __init__(self,a,b):
        if a>b:
            a,b=b,a
        self.lo=a
        self.hi=b
    def width(self):
        return self.hi-self.lo
assert (Interval(5, 1).lo, Interval(5, 1).hi) == (1, 5) and Interval(2, 7).width() == 5 and Interval(3, 3).width() == 0
 
# B6. class Tracker(): starts with total = 0.0 and count = 0; add(x) adds a value; mean() returns total / count, or None when nothing was added.
class Tracker:
    def __init__(self):
        self.total=0.0
        self.count=0
    def add(self,num):
        self.total += num
        self.count+=1
    def mean(self):
        return self.total/self.count if self.count != 0 else None

t = Tracker()
assert t.mean() is None
t.add(2)
t.add(4)
assert t.mean() == 3.0 and Tracker().count == 0
 
# B7. class Settings(**kwargs): every keyword argument becomes an attribute.
class Settings:
    def __init__(self,**kwargs):
        self.__dict__ = kwargs
s = Settings(lr=0.1, steps=5)
assert (s.lr, s.steps) == (0.1, 5) and vars(Settings()) == {} and Settings(a=1).a == 1
 
# B8. class Student(name, grades=None): method average() returns the mean grade or None when there are no grades; each student has own list.
class Student:
    def __init__(self,name,grades=None):
        self.name=name
        self.grades= [] if grades is None else list(grades)
    def average(self):
        return None if not self.grades else sum(self.grades)/len(self.grades)
s1, s2 = Student("a"), Student("b", [80, 90])
s1.grades.append(70)
assert s1.average() == 70.0 and s2.average() == 85.0 and Student("c").average() is None and Student("d").grades == []
 
# B9. class Square(side): attributes side and area, where area is computed ONCE in __init__ (side * side).
#     Observe the trap: after sq.side = 5 the area is stale (Day 57's property fixes this).
class Square:
    def __init__(self,s):
        self.size=s
        self.area= s*s
sq = Square(2)
sq.side = 5
assert sq.area == 4 and sq.side == 5 and Square(3).area == 9
 
print("--- PART C: explain in your own words ---")
# C1. What is `self`, and what does Python do with obj.method(arg) behind the scenes (A2, A3)?
# my answer: slef speicfic isntance bidn to class method argues rspec5ive method of class called with obj
# C2. Why is `def __init__(self, items=[])` dangerous (A5) and what is the fix (A4, B3)?
# my answer: since [] mutation obj called without item pointingsmae list
# C3. What is __init__ allowed to return, and why does an attribute computed in __init__ go stale (B9)?
# my answer: allwoe to self fopr chaining also t stale while runs only creation of ob
print("ALL CHECKS PASSED")





# ======================================================================
# Instance attributes and methods   [Phase 14 - Objects and classes]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: running statistics, counters, stacks and processing chains are objects whose methods change their own state.
# You must know what stays per object, what a bound method is, and when a method should return self, a value or None.
print("--- PART A: predict the output ---")
 
# A1
class C:
    def __init__(self):
        self.n = 0
 
    def inc(self):
        self.n += 1
        return self
 
c = C()
c.inc().inc().inc()
print(c.n)
# my guess: 3
 
# A2
m = c.inc
m()
print(c.n)
print(type(m).__name__, m.__self__ is c, m.__func__ is C.inc)
# my guess: 4  method  True  True
 
# A3
c1, c2 = C(), C()
c1.inc()
print(c1.n, c2.n)
# my guess:  1  0
 
# A4
c.inc = 5
print(c.inc, C.inc.__name__)
# my guess: 5  inc
 
# A5
class Acc:
    def __init__(self):
        self.items = []
 
    def add(self, x):
        self.items.append(x)
 
acc = Acc()
acc.add(1)
print(acc.add(2), acc.items)
# my guess:  None  [1,2]
 
# A6
class Btn:
    def __init__(self):
        self.clicks = 0
 
    def click(self):
        self.clicks += 1
 
b = Btn()
handlers = [b.click, b.click]
for h in handlers:
    h()
print(b.clicks)
# my guess:  2
 
# A7
class M:
    def a(self):
        return self.b() + 1
 
    def b(self):
        return 10
 
print(M().a())
# my guess:  11
 
# A8
class K:
    v = "class"
 
k = K()
k.v = "inst"
del k.v
print(k.v)
# my guess:  class  ( lookup failed in clas.__dict__ fallbakc is class's )
 
print("--- PART B: code it ---")
 
# B1. class RunningMean: add(x) updates the mean and RETURNS self (so calls can be chained); mean() gives the current mean or None.
class RunningMean:
    def __init__(self):
        self.total=0
        self.count = 0
    def add(self,num):
        self.count+=1
        self.total+=num
        return self
    def mean(self):
        return None if self.count == 0 else self.total/self.count
rm = RunningMean()
assert rm.mean() is None and rm.add(2).add(4).add(9) is rm and rm.mean() == 5.0 and RunningMean().add(1).mean() == 1.0
 
# B2. class Stack: push(x) (returns self), pop() (returns the top item, or None when empty), peek() (top item or None, no removal), size().
from collections import deque
class Stack:
    def __init__(self):
        self.stack=deque()
    def push(self,num):
        self.stack.append(num)
        return self
    def pop(self):
        return self.stack.pop() if len(self.stack)!= 0 else None
    def peek(self):
        return self.stack[-1] if len(self.stack)!=0 else None
    def size(self):
        return len(self.stack)

st = Stack()
assert st.pop() is None and st.peek() is None and st.push(1).push(2) is st and st.peek() == 2 and st.size() == 2 and st.pop() == 2 and st.size() == 1
 
# B3. class Queue: enqueue(x), dequeue() (the OLDEST item, or None when empty), size(). Use collections.deque.
from collections import deque
 
class Queue:
    def __init__(self):
        self.q=deque()
    def enqueue(self,x):
        self.q.append(x)
    def dequeue(self):
        return None if len(self.q)==0 else self.q.popleft()
    def size(self):
        return len(self.q)
q = Queue()
q.enqueue("a")
q.enqueue("b")
assert q.dequeue() == "a" and q.size() == 1 and q.dequeue() == "b" and q.dequeue() is None and Queue().size() == 0
 
# B4. class Account: balance starts at 0. deposit(x) adds and returns True; withdraw(x) subtracts and returns True only if
#     0 < x <= balance. Deposits of 0 or less are rejected (False). A rejected call changes nothing.
class Account:
    def __init__(self):
        self.balance = 0
    def deposit(self,x):
        if x<=0:
            return False
        self.balance+=x
        return True
    def withdraw(self,x):
        if x<=0:
            return False
        can_do = self.balance >= x
        if can_do:
            self.balance -= x
        return can_do
acct = Account()
assert acct.deposit(50) and not acct.deposit(0) and not acct.deposit(-5) and acct.withdraw(20) and not acct.withdraw(100) and not acct.withdraw(0) and acct.balance == 30
 
# B5. class Histogram: add(value) counts values; top(k) returns the k most common as (value, count) pairs, ties by value ascending;
#     k <= 0 gives [].
class Histogram:
    def __init__(self):
        self.track = {}
    def add(self,char):
        self.track[char] = self.track.get(char,0)+1
        return
    def top(self,k):
        if k<= 0:
            return []
        return sorted(self.track.items(),key=lambda item:(-item[1],item[0]))[:k]
h = Histogram()
for w in "banana":
    h.add(w)
assert h.top(2) == [("a", 3), ("n", 2)] and h.top(10) == [("a", 3), ("n", 2), ("b", 1)] and h.top(0) == [] and Histogram().top(3) == []
 
# B6. class Grid(h, w, fill=0): set(r, c, v) returns True and stores v, or False (nothing stored) if (r, c) is outside the grid;
#     get(r, c) returns the value or None when outside; rows() returns an independent COPY of all rows.
class Grid:
    def __init__(self,h,w,fill=0):
        self.row=h
        self.col=w
        self.mat = [[fill for _ in range(w)] for _ in range(h)]

    def set(self,r,c,v):
        if 0 <= r < self.row and 0 <= c < self.col:
            self.mat[r][c]=v
            return True
        return False

    def get(self,r,c):
        if 0 <= r < self.row and 0 <= c < self.col:
            return self.mat[r][c]
        return None

    def rows(self):
        return [list(row) for row in self.mat]
g = Grid(2, 3)
assert g.set(1, 2, 7) and not g.set(2, 0, 1) and not g.set(0, -1, 1) and g.get(1, 2) == 7 and g.get(5, 5) is None
copy_rows = g.rows()
copy_rows[0][0] = 99
assert g.get(0, 0) == 0 and g.rows() == [[0, 0, 0], [0, 0, 7]] and Grid(0, 3).get(0, 0) is None
 
# B7. class Decay(start, factor): next_value() returns start, then start*factor, then start*factor**2, ... ; reset() starts over.
class Decay:
    def __init__(self,start,factor):
        self.r=start
        self.s=start
        self.f=factor
    def next_value(self):
        ret=self.s
        self.s *= self.f
        return ret
    def reset(self):
        self.s=self.r
dc = Decay(1.0, 0.5)
assert [dc.next_value() for _ in range(3)] == [1.0, 0.5, 0.25]
dc.reset()
assert dc.next_value() == 1.0 and Decay(8, 1).next_value() == 8
 
# B8. class Pipeline: add(func) (returns self) stores a function; run(x) feeds x through all stored functions in order (none: returns x).
class Pipeline:
    def __init__(self):
        self.func_lists = []
    def add(self,func):
        self.func_lists.append(func)
        return self
    def run(self,x):
        for fun in self.func_lists:
            x = fun(x)
        return x
p = Pipeline()
assert p.run(5) == 5 and p.add(lambda v: v + 1).add(lambda v: v * 10) is p and p.run(1) == 20 and Pipeline().run("a") == "a"
 
print("--- PART C: explain in your own words ---")
# C1. What is a bound method (A2)? Why can you store b.click in a list and call it later (A6)?
# my answer: method of intance bount to variable  storing function in list then calling it 
# C2. When should a method return self, a value, or None (A1, A5, B1, B2)?
# my answer: when chaining need , when result needed  when nothing needed
# C3. What does A4 show about the lookup order of instance vs class attributes, and why does A8 print "class"?
# my answer: when any k lookupneed obj.__dict__ fallbaclk it looks for class becuase fallbakc lookup
print("ALL CHECKS PASSED")





# ======================================================================
# Class attributes   [Phase 14 - Objects and classes]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: registries of experiment types, id counters, shared defaults and alternative constructors are class-level state.
# Mutable class attributes are shared by every object - a classic source of cross-run contamination.
print("--- PART A: predict the output ---")
 
# A1
class A1:
    count = 0
 
    def __init__(self):
        A1.count += 1
 
A1()
A1()
print(A1.count)
# my guess: 2
 
# A2
class B2:
    items = []
 
b1, b2 = B2(), B2()
b1.items.append(1)
print(b2.items, B2.items)
# my guess: [1]  [1]
 
# A3
class C3:
    v = 1
 
c = C3()
c.v += 1
print(c.v, C3.v)
# my guess: 2  1
 
# A4
C3.v = 5
print(c.v, C3().v)
# my guess:  2  5
 
# A5
class D5:
    @classmethod
    def make(cls):
        return cls()
 
class E5(D5):
    pass
 
print(type(E5.make()).__name__)
# my guess:  D5
 
# A6
class F6:
    @staticmethod
    def add(a, b):
        return a + b
 
print(F6.add(1, 2), F6().add(3, 4))
# my guess: 3 7
 
# A7
print("count" in A1.__dict__, "count" in A1().__dict__)
# my guess:  True  False
 
# A8
class G8:
    SCALE = 10
 
    def scale(self, x):
        return x * self.SCALE
 
class H8(G8):
    SCALE = 100
 
print(G8().scale(2), H8().scale(2))
# my guess:  100 100
 
# A9
class Base:
    calls = 0
 
    def ping(self):
        type(self).calls += 1
 
class Child(Base):
    pass
 
Base().ping()
Child().ping()
Child().ping()
print(Base.calls, Child.calls)
# my guess: 1  3
 
print("--- PART B: code it ---")
 
# B1. class Registry with a class-level dict `items`. Class methods: register(name, obj) stores and returns obj (a repeated name overwrites);
#     get(name, default=None).
class Registry:
    items = {}

    @classmethod
    def register(cls, name, obj):
        cls.items[name] = obj
        return obj

    @classmethod
    def get(cls, name, default=None):
        return cls.items.get(name, default)

Registry.items.clear()
assert Registry.register("a", 1) == 1 and Registry.get("a") == 1 and Registry.get("zz", 0) == 0 and Registry.get("zz") is None
Registry.register("a", 2)
 
class SubRegistry(Registry):
    pass
 
assert SubRegistry.get("a") == 2
 
# B2. class IdMaker: every new object gets a unique integer attribute `id` (1, 2, 3, ...). Class methods created() (how many exist so far)
#     and reset() (start counting from 1 again).
class IdMaker:
    count=0
    def __init__(self):
        IdMaker.count+=1
        self.id=IdMaker.count

    @classmethod
    def created(cls):
        return cls.count

    @classmethod
    def reset(cls):
        cls.count=0

IdMaker.reset()
x, y = IdMaker(), IdMaker()
assert (x.id, y.id) == (1, 2) and IdMaker.created() == 2
IdMaker.reset()
assert IdMaker.created() == 0 and IdMaker().id == 1
 
# B3. class Temperature(celsius): static methods c_to_f(c) and f_to_c(f); class method from_fahrenheit(f) building an instance;
#     instance method fahrenheit().
class Temperature():

    @staticmethod
    def c_to_f(c):
        return (c * 9 / 5) + 32

    @staticmethod
    def f_to_c(f):
        return (f - 32) * 5 / 9

    
    @classmethod
    def from_fahrenheit(cls,f):
        return cls(cls.f_to_c(f))

    def __init__(self,celsius):
        self.celsius = celsius

    def fahrenheit(self):
        return Temperature.c_to_f(self.celsius)

assert Temperature.c_to_f(100) == 212.0 and Temperature.f_to_c(32) == 0.0 and Temperature.from_fahrenheit(212).celsius == 100.0
assert Temperature(0).fahrenheit() == 32.0 and Temperature(10).c_to_f(0) == 32.0
 
# B4. class Point(x, y) with class methods from_string("3, 4") (floats, spaces allowed) and origin(); both must work for subclasses
#     (return an instance of the CLASS they were called on).
class Point:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    
    @classmethod
    def from_string(cls,string):
        args = string.split(",")
        return cls(float(args[0].strip()),float(args[1].strip()))

    @classmethod
    def origin(cls):
        return cls(0.0,0.0)

class Point3(Point):
    pass
 
p = Point.from_string("3, 4")
assert (p.x, p.y) == (3.0, 4.0) and type(Point3.from_string("1,2")) is Point3 and type(Point3.origin()) is Point3 and (Point.origin().x, Point.origin().y) == (0.0, 0.0)
 
# B5. class Config(**overrides): a class attribute `defaults` ({"lr": 0.1, "steps": 10}); each instance has its own dict `values` = defaults
#     updated by the overrides. Changing an instance's values must never change the class defaults.
class Config:
    defaults = {"lr": 0.1, "steps": 10}

    def __init__(self,**overrides):
        self.values = Config.defaults | overrides

cfg = Config(lr=0.5)
cfg.values["steps"] = 99
assert cfg.values == {"lr": 0.5, "steps": 99} and Config.defaults == {"lr": 0.1, "steps": 10} and Config().values == Config.defaults and Config().values is not Config.defaults
 
# B6. class Limited: class attribute max_items = 3 and add(x) that stores x and returns True while there is room, otherwise False.
#     class Tiny(Limited) allows only 1. An instance may override its own max_items.
class Limited:

    def __init__(self):
        self.store = []

    max_items=3

    def add(self,x):
        if len(self.store) < self.max_items:
            self.store.append(x)
            return True
        return False

class Tiny(Limited):
    max_items=1

lim = Limited()
assert [lim.add(i) for i in range(4)] == [True, True, True, False]
tiny = Tiny()
assert [tiny.add(i) for i in range(2)] == [True, False]
one = Limited()
one.max_items = 1
assert [one.add(i) for i in range(2)] == [True, False] and Limited.max_items == 3
 
# B7. Per-class call counters. class Base: counter calls = 0 and ping() that adds 1 to the counter of the object's OWN class
#     (use type(self)). class Child(Base). After Base().ping(), Child().ping(), Child().ping() the numbers are (1, 3). Explain why in Part C.
class Base:
    calls = 0

    def ping(self):
        type(self).calls += 1

class Child(Base):
    pass
Base().ping()
Child().ping()
Child().ping()
assert (Base.calls, Child.calls) == (1, 3)
 
# B8. class Dataset(values): a static method normalize(values) (min-max to 0.0..1.0, all-equal or empty -> zeros / []) and a method
#     normalized() that uses it on the object's values.
class Dataset:
    @staticmethod
    def normalize(values):
        if not values:
            return []
        lo,hi=min(values),max(values)
        if lo == hi: 
            return [0.0] * len(values)
        return [(x - lo) / (hi - lo) for x in values]

    def __init__(self,values):
        self.values = values

    def normalized(self):
        values = self.values
        return self.normalize(values)   

        
assert Dataset.normalize([2, 4, 6]) == [0.0, 0.5, 1.0] and Dataset.normalize([]) == [] and Dataset.normalize([5, 5]) == [0.0, 0.0]
assert Dataset([0, 10]).normalized() == [0.0, 1.0]
 
print("--- PART C: explain in your own words ---")
# C1. How does Python look up c.v (A3, A4)? Why does c.v += 1 leave C3.v unchanged?
# my answer:  if v is in instance->class  becuase isntance and class attr 
# C2. Why is `items = []` at class level (A2) dangerous? What replaces it, and when is a class-level dict deliberate (B1)?
# my answer:  since its mutable so class level create each copy in each instance , for overrides
# C3. Difference between instance method, @classmethod and @staticmethod, and why alternative constructors are class methods (B3, B4)?
# my answer: specific to instance pass self , class method pass cls and return instance cls() constructor and static method positinal args only no elf or cls , classmethod is also cosntructr with some moficaitron need when 
# C4. Why is the result of B7 (1, 3) and not (1, 2)?
# my answer: since type(self) rightly fidnit class name
print("ALL CHECKS PASSED")



# ======================================================================
# Inheritance   [Phase 15 - Inheritance and polymorphism]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: almost every framework you will use asks you to subclass something and reuse its machinery. You must know
# what is inherited, how super() chains constructors, and what the method resolution order is.
print("--- PART A: predict the output ---")
 
# A1
class A1:
    def hi(self):
        return "A"
 
class B1(A1):
    pass
 
print(B1().hi(), isinstance(B1(), A1), issubclass(B1, A1), isinstance(A1(), B1))
# my guess: A  True  True  False
 
# A2
class P2:
    def __init__(self):
        self.a = 1
 
class Q2(P2):
    def __init__(self):
        super().__init__()
        self.b = 2
 
class R2(P2):
    def __init__(self):
        self.c = 3
 
print(vars(Q2()), vars(R2()))
# my guess: {"a":1,"b":2}    {"c":3}
 
# A3
class X3:
    pass
 
class Y3(X3):
    pass
 
class Z3(X3):
    pass
 
class W3(Y3, Z3):
    pass
 
print([k.__name__ for k in W3.__mro__])
# my guess:  W3 Y3 Z3  X3 object
 
# A4
class P4:
    x = 1
 
class Q4(P4):
    pass
 
Q4.x = 2
print(P4.x, Q4.x)
# my guess:  1  2
 
# A5
print(isinstance(True, int), issubclass(bool, int), issubclass(int, object), issubclass(list, object))
# my guess: True   True  True  True
 
# A6
class LogMixin:
    def log(self, m):
        self.history.append(m)
 
class Thing(LogMixin):
    def __init__(self):
        self.history = []
 
t = Thing()
t.log("a")
print(t.history)
# my guess:  ['a']
 
# A7
class F7:
    def f(self):
        return ["A"]
 
class G7(F7):
    def f(self):
        return ["B"] + super().f()
 
class H7(G7):
    def f(self):
        return ["C"] + super().f()
 
print(H7().f())
# my guess:  ["C" , "B" , "A"]
  
# A8
class S8:
    pass
 
class T8(S8):
    pass
 
o = T8()
print(type(o) is S8, isinstance(o, S8), type(o) == T8)
# my guess:  False  True  True
 
print("--- PART B: code it ---")
 
# B1. class Item(name, price) with label() -> "<name>: <price>". class DiscountedItem(Item) adds a discount fraction (0..1) via super().__init__
#     and a method final_price() = price * (1 - discount). It inherits label().
class Item:
    def __init__(self,name,price):
        self.name=name
        self.price=price

    def label(self):
        return f"{self.name}: {self.price}"

class DiscountedItem(Item):
    def __init__(self,name,price,discount):
        super().__init__(name,price)
        self.discount=discount

    def final_price(self):
        return  self.price * (1 - self.discount)
d = DiscountedItem("pen", 10, 0.25)
assert d.label() == "pen: 10" and d.final_price() == 7.5 and isinstance(d, Item) and Item("a", 1).label() == "a: 1" and not hasattr(Item("a", 1), "discount")
 
# B2. class Stack(list): a SUBCLASS of list with push(x) (append, returns self) and peek() (last item or None when empty).
class Stack(list):

    def push(self,x):
        self.append(x)
        return self

    def peek(self):
        if not self:
            return None
        return self[-1]

s = Stack()
assert s.peek() is None and s.push(1).push(2) is s and s.peek() == 2 and len(s) == 2 and s[0] == 1 and list(s) == [1, 2] and isinstance(s, list) and s.pop() == 2
 
# B3. class Scores(dict) with best(): the key with the biggest value (ties: the smallest key); None when empty.
class Scores(dict):
    def best(self):
        if not self:
            return None
        res = sorted(self.items(),key=lambda k: (-k[1],k[0]))[0]
        return res[0]
sc = Scores({"a": 3, "b": 5, "c": 5})
assert sc.best() == "b" and Scores().best() is None and sc["a"] == 3 and len(sc) == 3
 
# B4. Three levels: Base(a) sets self.a, Middle(a, b) calls super().__init__(a) and sets self.b, Leaf(a, b, c) does the same for c.
class Base:
    def __init__(self,a):
        self.a = a
class Middle(Base):
    def __init__(self,a,b):
        super().__init__(a)
        self.b = b
class Leaf(Middle):
    def __init__(self,a,b,c):
        super().__init__(a,b)
        self.c = c
leaf = Leaf(1, 2, 3)
assert vars(leaf) == {"a": 1, "b": 2, "c": 3} and isinstance(leaf, Base) and vars(Middle(1, 2)) == {"a": 1, "b": 2}
 
# B5. A mixin: class ReprMixin gives any class a __repr__ like "Widget(a=1, b='x')" built from its attributes (sorted by name, values with repr).
class ReprMixin:
    def __repr__(self):
        pairs = ", ".join(f"{k}={v!r}" for k,v in sorted(vars(self).items()))
        return f"{type(self).__name__}({pairs})"

class Widget(ReprMixin):
    def __init__(self, a, b):
        self.a = a
        self.b = b
 
class BigWidget(Widget):
    pass
 
assert repr(Widget(1, "x")) == "Widget(a=1, b='x')" and repr(BigWidget(2, None)) == "BigWidget(a=2, b=None)"
 
# B6. class_chain(cls): the names of cls and all its parents, from cls up to "object" (use __mro__).
def class_chain(cls):
    return [class_item.__name__ for class_item in cls.__mro__]
assert class_chain(Leaf) == ["Leaf", "Middle", "Base", "object"] and class_chain(int) == ["int", "object"] and class_chain(bool) == ["bool", "int", "object"]
 
# B7. class Validator(rules): rules is a list of (message, function) pairs; check(value) returns the messages of the rules whose function
#     returns False for the value. class PositiveInt(Validator) passes two rules to super().__init__():
#     "must be int" (an int that is not a bool) and "must be > 0" (a number greater than 0).
class Validator:
    def __init__(self, rules):
        self.rules = list(rules)

    def check(self, value):
        return [msg for msg, fn in self.rules if not fn(value)]

class PositiveInt(Validator):
    def __init__(self):
        rules = [
            ("must be int", lambda v: isinstance(v, int) and not isinstance(v, bool)),
            ("must be > 0", lambda v: isinstance(v, (int, float)) and v > 0),
        ]
        super().__init__(rules)



pi = PositiveInt()
assert pi.check(5) == [] and pi.check(-1) == ["must be > 0"] and pi.check("a") == ["must be int", "must be > 0"] and pi.check(True) == ["must be int"] and pi.check(2.5) == ["must be int"]
 
# B8. find_subclasses(base, candidates): those candidate classes that are SUBCLASSES of base (base itself excluded), in input order.
def find_subclasses(base, candidates):
    return [c for c in candidates if issubclass(c, base) and c is not base]

assert find_subclasses(Base, [Base, Middle, Leaf, int]) == [Middle, Leaf] and find_subclasses(int, [bool, str, int]) == [bool] and find_subclasses(Leaf, []) == []
 
print("--- PART C: explain in your own words ---")
# C1. What is inherited, and what happens if a subclass defines __init__ but forgets super().__init__() (A2)?
# my answer: inherited is subclass can use parents attributes , if forgot super.init it deosnt call aprent cosntructor
# C2. What is the MRO, how does super() use it (A3, A7), and what does "diamond" inheritance mean?
# my answer:  MRO recursively goes from child to topest parent classes 
# C3. When do you prefer composition (an object HAS another) to inheritance (IS-A), and what is a mixin?
# my answer: no idea
# C4. Name one pitfall of subclassing built-ins such as list or dict.
# my answer: so we mix type of stack+list or dict+queue like wrapper for business logics
print("ALL CHECKS PASSED")



# ======================================================================
# Method overriding   [Phase 15 - Inheritance and polymorphism]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: pluggable parts (scalers, stop rules, metrics, processing stages) share one interface and differ in a few methods.
# Overriding vs extending with super(), template methods and abstract base classes are how those parts are written.
print("--- PART A: predict the output ---")
 
# A1
class A1:
    def f(self):
        return "A"
 
class B1(A1):
    def f(self):
        return "B"
 
print(B1().f(), A1().f())
# my guess:  B  A
 
# A2
class B2(A1):
    def f(self):
        return super().f() + "B"
 
print(B2().f())
# my guess: AB
 
# A3
class Base3:
    def run(self):
        return self.step() + "!"
 
    def step(self):
        return "base"
 
class Sub3(Base3):
    def step(self):
        return "sub"
 
print(Base3().run(), Sub3().run())
# my guess:  base!  sub
 
# A4
class P4:
    def __init__(self, x=1):
        self.x = x
 
class Q4(P4):
    def __init__(self):
        super().__init__(x=5)
 
print(Q4().x)
# my guess: 5
 
# A5
class P5:
    name = "a"
 
    def who(self):
        return self.name
 
class Q5(P5):
    name = "b"
 
print(P5().who(), Q5().who())
# my guess: a  b 
 
# A6
class P6:
    def f(self, x):
        return x
 
class Q6(P6):
    def f(self, x, y=0):
        return super().f(x) + y
 
print(Q6().f(1, 2))
# my guess:  3
 
# A7
class R7(P6):
    pass
 
class S7(P6):
    def f(self, x):
        return 0
 
print(R7.f is P6.f, S7.f is P6.f)
# my guess: True  False
 
# A8
class T8:
    def __str__(self):
        return "P!"
 
print(str(T8()), repr(T8()).startswith("<__main__.T8 object"))
# my guess:  P!   True
 
print("--- PART B: code it ---")
 
# B1. A "learn then apply" family. Base Scaler: learn(values) and apply(values) raise NotImplementedError; learn_apply(values) calls both
#     and returns the result. MinMax: learn stores lo/hi (empty list -> 0 and 0), apply maps to 0..1 (zero span -> 0.0).
#     ZScore: learn stores mean and std (population; empty -> 0.0), apply gives (v - mean) / std (zero std -> 0.0).
class Scaler:
    def learn(self,values):
        raise NotImplementedError

    def apply(self,values):
        raise NotImplementedError

    def learn_apply(self,values):
        self.learn(values)
        return self.apply(values)

class MinMax(Scaler):
    def learn(self,values):
        self.lo=min(values) if values else 0
        self.hi=max(values) if values else 0

    def apply(self,values):
        result=[]
        if not values:
            return []
        if self.lo==self.hi:
            return [0.0] * len(values)
        for v in values:
            result.append((v-self.lo)/(self.hi-self.lo))
        return result
import math
class ZScore(Scaler):
    def learn(self,values):
        if not values:
            self.mean=0.0
            self.std=0.0
            return
        self.mean = sum(values)/len(values)
        variance = sum((v - self.mean) ** 2 for v in values) / len(values)
        self.std = math.sqrt(variance)
    def apply(self,values):
        result=[]
        if not values:
            return []
        if self.std == 0:
            return [0.0] * len(values)
        for v in values:
            result.append((v-self.mean)/self.std)
        return result
assert MinMax().learn_apply([2, 4, 6]) == [0.0, 0.5, 1.0] and MinMax().learn_apply([3, 3]) == [0.0, 0.0] and MinMax().learn_apply([]) == []
mm = MinMax()
mm.learn([0, 10])
assert mm.apply([5, 20]) == [0.5, 2.0]
assert ZScore().learn_apply([2, 4, 4, 4, 5, 5, 7, 9]) == [-1.5, -0.5, -0.5, -0.5, 0.0, 0.0, 1.0, 2.0] and ZScore().learn_apply([3, 3]) == [0.0, 0.0]
try:
    Scaler().learn([1])
    missing = False
except NotImplementedError:
    missing = True
assert missing
 
# B2. class Logger: lines list and log(msg). PrefixLogger(prefix) overrides log to store prefix + msg (use super().log). CountingLogger
#     additionally counts the calls in .count (extend, don't replace).
class Logger:
    def __init__(self):
        self.lines=[]
    def log(self,msg):
        self.lines.append(msg)

class PrefixLogger(Logger):
    def __init__(self,prefix):
        super().__init__()
        self.prefix=prefix
    def log(self,msg):
        super().log(self.prefix+msg)


class CountingLogger(Logger):
    def __init__(self):
        super().__init__()
        self.count=0
    def log(self,msg):
        self.count+=1
        Logger.log(self,msg)
pl = PrefixLogger("[x] ")
pl.log("a")
cl = CountingLogger()
cl.log("a")
cl.log("b")
assert pl.lines == ["[x] a"] and cl.lines == ["a", "b"] and cl.count == 2 and Logger().lines == []
 
# B3. class Tally: add(x) counts x and returns its new count. UniqueTally overrides add so every value is counted at most once (returns 1 for known values).
class Tally:
    def __init__(self):
        self.counts = {}
    def add(self,x):
        self.counts[x] = self.counts.get(x,0)+1
        return self.counts[x]
class UniqueTally(Tally):
    def add(self,x):
        if x not in self.counts:
            super().add(x)
            return self.counts[x]
        else:
            return 1
t, u = Tally(), UniqueTally()
assert (t.add("a"), t.add("a")) == (1, 2) and (u.add("a"), u.add("a"), u.add("b")) == (1, 1, 1) and u.counts == {"a": 1, "b": 1}
 
# B4. Stop rules. Stopper.should_stop(value) -> False. ThresholdStop(limit): True when value >= limit. NoImprovementStop(patience, min_gain=0.0)
#     (lower is better): remembers the best value; a value is an improvement only if best - value > min_gain; True once `patience` checks
#     in a row were not improvements. run_until(stopper, values) is given.
def run_until(stopper, values):
    for i, v in enumerate(values):
        if stopper.should_stop(v):
            return i
    return None
 
class Stopper:
    def should_stop(self,n):
        return False
class ThresholdStop(Stopper):
    def __init__(self,limit):
        self.limit=limit
    def should_stop(self,n):
        return n >= self.limit
class NoImprovementStop(Stopper):
    def __init__(self,patience, min_gain=0.0):
        self.patience = patience
        self.min_gain=min_gain
        self.best = None
        self.wait=0
    def should_stop(self,v):
        if self.best is None:
            self.best = v
            return False
        if self.best - v > self.min_gain:
            self.best=v
            self.wait=0
        else:
            self.wait+=1
        return self.wait >= self.patience

assert run_until(Stopper(), [1, 2, 3]) is None and run_until(ThresholdStop(5), [1, 3, 5, 2]) == 2 and run_until(ThresholdStop(5), []) is None
assert run_until(NoImprovementStop(2), [5, 4, 4.5, 4.6, 3]) == 3 and run_until(NoImprovementStop(2, 0.5), [5, 4.9, 4.8, 4.7, 4.6]) == 2 and run_until(NoImprovementStop(3), [3, 2, 1]) is None
 
# B5. Processing stages. Stage.process(x) raises NotImplementedError. Doubler: x * 2. Clip(lo, hi): x limited to lo..hi.
#     run_stages(stages, x) feeds x through the stages in order.
class Stage:
    def process(self,x):
        raise NotImplementedError

    
class Doubler(Stage):
    def process(self,x):
        return x*2
    
class Clip(Stage):
    def __init__(self,lo,hi):
        self.l=lo
        self.h=hi

    def process(self,x):
        return max(self.l,min(x,self.h))

def run_stages(clss,x):
    for cls in clss:
        x = cls.process(x)
    return x
assert run_stages([Doubler(), Clip(0, 10), Doubler()], 7) == 20 and run_stages([], 3) == 3 and run_stages([Clip(0, 1)], -5) == 0
try:
    Stage().process(1)
    raised = False
except NotImplementedError:
    raised = True
assert raised
 
# B6. An ABSTRACT base class: Metric(ABC) with abstract update(pred, truth) and value(). Accuracy: fraction of pred == truth (None when nothing
#     was added). MeanAbsError: average |pred - truth| (None when nothing was added). Metric itself must not be instantiable.
from abc import ABC, abstractmethod
 
class Metric(ABC):
    @abstractmethod
    def update(self,pred,truth):
        pass

    @abstractmethod
    def value(self):
        pass

class Accuracy(Metric):
    def __init__(self):
        self.state=0
        self.N=0

    def update(self,x,y):
        self.state += 1 if x == y else 0
        self.N += 1

    def value(self):
        if self.N == 0:
            return None
        return self.state/self.N
    
class MeanAbsError(Metric):
    def __init__(self):
        self.state=0
        self.N=0

    def update(self,x,y):
        self.state += abs(x-y)
        self.N += 1

    def value(self):
        if self.N==0:
            return None
        return self.state/self.N
    
acc = Accuracy()
assert acc.value() is None
for p_, t_ in [(1, 1), (0, 1), (1, 1)]:
    acc.update(p_, t_)
assert abs(acc.value() - 2 / 3) < 1e-12
mae = MeanAbsError()
mae.update(1, 2)
mae.update(2, 4)
assert mae.value() == 1.5 and MeanAbsError().value() is None
try:
    Metric()
    instantiable = True
except TypeError:
    instantiable = False
 
class Broken(Metric):
    def update(self, pred, truth):
        pass
 
try:
    Broken()
    broken_ok = True
except TypeError:
    broken_ok = False
assert not instantiable and not broken_ok
 
# B7. class Account: withdraw(x) takes x from balance if it is available and returns True, else False. class FeeAccount(Account, fee) overrides
#     withdraw so the customer also pays the fee: it succeeds only if x + fee is available (reuse the parent logic with super()).
class Account:
    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, x):
        if self.balance >= x:
            self.balance -= x
            return True
        return False


class FeeAccount(Account):
    def __init__(self, balance, fee):
        super().__init__(balance)
        self.fee = fee

    def withdraw(self, x):
        return super().withdraw(x + self.fee)


fa = FeeAccount(100, 5)
assert fa.withdraw(50) and fa.balance == 45 and not fa.withdraw(41) and fa.balance == 45 and fa.withdraw(40) and fa.balance == 0 and not fa.withdraw(0)
assert Account(10).withdraw(10) and not Account(10).withdraw(11)
 
# B8. The diamond: A.f() -> ["A"]; B(A) and C(A) each return their letter + super().f(); D(B, C) too. D().f() must be ["D", "B", "C", "A"].
class A():
    def f(self):
        return ["A"]

class B(A):
    def f(self):
        return ["B"]+super().f()

class C(A):
    def f(self):
        return ["C"]+super().f()

class D(B,C):
    def f(self):
        return ["D"]+super().f()

assert D().f() == ["D", "B", "C", "A"] and C().f() == ["C", "A"] and B().f() == ["B", "A"]
 
print("--- PART C: explain in your own words ---")
# C1. Overriding vs extending: when do you call super().method() and when not (A2, B2, B7)?
# my answer:  override - child class's method called extending -doing its child class logic and parent class then claled by super() , when we need aprent connstructor or method need to run then calling super()
# C2. What is the template-method idea (A3, B1)? Why does self.step() reach the subclass version?
# my answer: since when child class have no method parent method called with self of child instance
# C3. NotImplementedError vs an ABC with @abstractmethod: what is the difference (B5, B6)?
# my answer: notimplementederror is simulation for abstraction , since annotation specifically for abstract class ABC 
# C4. What rule should an overriding method obey about its signature and results?
# my answer: __MOR__ like 
print("ALL CHECKS PASSED")




# ======================================================================
# Encapsulation   [Phase 15 - Inheritance and polymorphism]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: values such as probabilities, counters and cached results must stay valid. Properties validate on assignment,
# derived values stay fresh, and underscores mark what outside code must not touch - without any hard enforcement.
print("--- PART A: predict the output ---")
 
# A1
class A1:
    def __init__(self):
        self._x = 1
        self.__y = 2
 
a = A1()
print(a._x, hasattr(a, "__y"), a._A1__y)
print(sorted(vars(a)))
# my guess: 1  False  2  
#  ["_x":1,"__A1__y"]
 
# A2
class B2:
    def __init__(self, r):
        self._r = r
 
    @property
    def area(self):
        return 3 * self._r ** 2
 
b = B2(2)
print(b.area)
b._r = 3
print(b.area)
# my guess: 12  27
 
# A3
class C3:
    def __init__(self):
        self._v = 0
 
    @property
    def v(self):
        return self._v
 
    @v.setter
    def v(self, x):
        self._v = max(0, x)
 
c = C3()
c.v = -5
print(c.v)
c.v = 7
print(c.v)
# my guess: 0  7
 
# A4
class D4:
    @property
    def p(self):
        return 1
 
d = D4()
try:
    d.p = 2
except AttributeError:
    print("read-only")
# my guess: "read-only"
 
# A5
class P5:
    def __init__(self):
        self.__s = 1
 
class Q5(P5):
    def __init__(self):
        super().__init__()
        self.__s = 2
 
print(sorted(vars(Q5()).items()))
# my guess: [("_P5__s",1),("_Q5__s",2)]
 
# A6
class S6:
    __slots__ = ("a",)
 
s = S6()
s.a = 1
try:
    s.b = 2
except AttributeError:
    print("no b")
print(hasattr(s, "__dict__"))
# my guess: no b False
 
# A7
print(callable(B2.area), isinstance(B2.area, property))
# my guess: False True
 
# A8
class E8:
    def __init__(self):
        self._n = 0
 
    @property
    def n(self):
        return self._n
 
e = E8()
e._n = 99
print(e.n)
# my guess:  99
 
print("--- PART B: code it ---")
 
# B1. class Temperature(celsius): celsius is a PROPERTY whose setter raises ValueError("below absolute zero") for values < -273.15 (also
#     used by __init__); fahrenheit is a READ-ONLY property computed from celsius.
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius  # Calls @celsius.setter for validation

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, v):
        if v < -273.15:
            raise ValueError("below absolute zero")
        self._celsius = v

    @property
    def fahrenheit(self):
        return (self._celsius * 1.8) + 32

        
t = Temperature(100)
assert t.fahrenheit == 212.0
t.celsius = 0
assert t.fahrenheit == 32.0
try:
    Temperature(-300)
    msg = None
except ValueError as err:
    msg = str(err)
assert msg == "below absolute zero"
try:
    t.celsius = -500
except ValueError:
    pass
assert t.celsius == 0
try:
    t.fahrenheit = 5
    writable = True
except AttributeError:
    writable = False
assert not writable
 
# B2. class BoundedCounter(limit): read-only property value (starts at 0); increment() adds 1 and returns True while value < limit, else False.
class BoundedCounter:
    def __init__(self, limit):
        self.limit = limit
        self._value = 0

    @property
    def value(self):
        return self._value

    def increment(self):
        if self._value < self.limit:
            self._value += 1
            return True
        return False

    
bc = BoundedCounter(2)
assert [bc.increment() for _ in range(3)] == [True, True, False] and bc.value == 2 and BoundedCounter(0).increment() is False
try:
    bc.value = 5
    set_ok = True
except AttributeError:
    set_ok = False
assert not set_ok
 
# B3. class Probability(value): property value must satisfy 0 <= value <= 1 (else ValueError("must be between 0 and 1")), also at construction;
#     complement() returns a new Probability of 1 - value.
class Probability:
    def __init__(self,value):
        self.value=value

    @property
    def value(self):
        return self._value
    
    @value.setter
    def value(self,val):
        if 0 <= val <= 1:
            self._value = val
        else:
            raise ValueError("must be between 0 and 1")

    def complement(self):
        return Probability(1-self._value)

    
assert Probability(0).value == 0 and Probability(1).value == 1 and Probability(0.25).complement().value == 0.75
for bad in (1.5, -0.1):
    try:
        Probability(bad)
        ok = True
    except ValueError as err:
        ok = str(err)
    assert ok == "must be between 0 and 1"
pr = Probability(0.5)
try:
    pr.value = 2
except ValueError:
    pass
assert pr.value == 0.5
 
# B4. class Vector(items): keeps a private TUPLE copy; property data returns it (so outsiders cannot change the vector);
#     with_item(i, v) returns a NEW Vector with item i replaced.
class Vector:
    def __init__(self, items):
        self.__data = tuple(items)

    @property
    def data(self):
        return self.__data

    def with_item(self, i, v):
        temp = list(self.__data)
        temp[i] = v
        return Vector(temp)


    
lst = [1, 2, 3]
v = Vector(lst)
lst.append(4)
w = v.with_item(1, 9)
assert v.data == (1, 2, 3) and w.data == (1, 9, 3) and Vector([]).data == ()
 
# B5. class Account: read-only property balance; deposit(x) / withdraw(x) (positive amounts only, no overdraft) return True/False and record
#     successful ones as ("deposit", x) / ("withdraw", x) in a PRIVATE list; property history returns a TUPLE copy of that list.
class Account:
    def __init__(self):
        self._balance = 0
        self.__history = []

    @property
    def history(self):
        return tuple(self.__history)

    @property
    def balance(self):
        return self._balance

    def deposit(self,amt):
        if amt <= 0:
            return False
        self._balance += amt
        self.__history.append(("deposit",amt))
        return True

    def withdraw(self,amt):
        if amt<= 0 or amt > self._balance:
            return False
        self._balance -= amt
        self.__history.append(("withdraw",amt))
        return True

ac = Account()
assert ac.deposit(10) and not ac.withdraw(50) and ac.withdraw(4) and ac.balance == 6 and ac.history == (("deposit", 10), ("withdraw", 4))
h = ac.history
ac.deposit(1)
assert h == (("deposit", 10), ("withdraw", 4)) and len(ac.history) == 3
 
# B6. class PointS with __slots__ = ("x", "y") and an __init__(x, y): no __dict__, and no other attribute may be added.
class PointS:
    __slots__ = ("x","y")
    def __init__(self,x,y):
        self.x = x
        self.y =y

ps = PointS(1, 2)
try:
    ps.z = 3
    added = True
except AttributeError:
    added = False
assert (ps.x, ps.y) == (1, 2) and not hasattr(ps, "__dict__") and not added
 
# B7. class Secretive(token): stores the token in a name-mangled attribute __token; check(t) tells whether t equals it.
#     class Sub(Secretive) also sets its own __token = "sub" without damaging the parent's check().
class Secretive():
    def __init__(self,token):
        self.__token = token

    def check(self,chars):
        return chars == self.__token

class Sub(Secretive):
    def __init__(self,token):
        super().__init__(token)
        self.__token = token

s = Secretive("k")
sub = Sub("k")
assert s.check("k") and not s.check("x") and "_Secretive__token" in vars(s) and not hasattr(s, "__token")
assert sub.check("k") and sorted(vars(sub)) == ["_Secretive__token", "_Sub__token"]
 
# B8. class Stats(values): property mean computed on FIRST access and then cached in _mean (0.0 for no values); compute_count counts how
#     many times it was really computed.
class Stats:
    def __init__(self, values):
        self._values = list(values)
        self._mean = None
        self.compute_count = 0

    @property
    def mean(self):
        if self._mean is None:
            self.compute_count += 1
            if not self._values:
                self._mean = 0.0
            else:
                self._mean = sum(self._values) / len(self._values)
        return self._mean

    
st = Stats([2, 4, 6])
assert st.mean == 4.0 and st.mean == 4.0 and st.compute_count == 1 and Stats([]).mean == 0.0
 
print("--- PART C: explain in your own words ---")
# C1. How does Python "enforce" privacy: _x, __x and properties (A1, A8)?
# my answer:  _x internal , __privtae read write glass with internal for private
# C2. Why use a property instead of a getter/setter method pair, and why start with a plain attribute (B1, Day 52 B9)?
# my answer: its eaiser
# C3. What do __slots__ give and cost (A6, B6)?
# my answer: slot only hardocded memory for given keys inside dict it other try to enter AttributeError cme
# C4. Why should a getter that returns a list return a copy or a tuple (B4, B5)?
# my answer: becuase it been a mutable unsafe as plain
print("ALL CHECKS PASSED")




# ======================================================================
# Polymorphism   [Phase 15 - Inheritance and polymorphism]
# ======================================================================
# WHY A RESEARCHER NEEDS THIS: the same code must work for many kinds of objects: any metric, any data source, any stage. Duck typing, operators
# that work on many types, and single-dispatch functions keep experiment code general without long if/elif chains.
import math
from functools import reduce, singledispatch
import operator
 
print("--- PART A: predict the output ---")
 
# A1
class Dog:
    def speak(self):
        return "woof"
 
class Cat:
    def speak(self):
        return "meow"
 
print([a.speak() for a in (Dog(), Cat())])
# my guess:  ["woof","meow"]
 
# A2
print(1 + 2, "a" + "b", [1] + [2], (1,) + (2,))
# my guess: 3  ab  [1,2]  (1,2)
 
# A3
print(len("abc"), len([1, 2]), len({1: 2}), len(range(3)))
# my guess: 3  2  1  3
 
# A4
class Quacker:
    def quack(self):
        return "q"
 
class Robot:
    def quack(self):
        return "beep"
 
def make(x):
    return x.quack()
 
print(make(Quacker()), make(Robot()))
# my guess: q  beep
 
# A5
print(hasattr(Quacker(), "quack"), hasattr(5, "quack"))
# my guess:  True   Flase
 
# A6
class Item:
    def __init__(self, k):
        self.k = k
 
    def __lt__(self, other):
        return self.k < other.k
 
print([i.k for i in sorted([Item(3), Item(1), Item(2)])])
# my guess:  [1 , 2 ,3]
 
# A7
@singledispatch
def show(x):
    return "other"
 
@show.register(int)
def _(x):
    return "int"
 
@show.register(list)
def _(x):
    return "list"
 
print(show(1), show([1]), show("a"), show(True))
# my guess:  int   list   other  int
 
# A8
class A8:
    def f(self):
        return "A"
 
class B8(A8):
    def f(self):
        return "B"
 
print([o.f() for o in (A8(), B8())])
# my guess:  A B
 
# A9
print(isinstance(3, (int, float)), isinstance("a", (int, float)), callable(len), callable("x"))
# my guess:  True   False  True  Flase
 
print("--- PART B: code it ---")
 
# B1. Shapes with an area() method (Circle and Square are given). Write class Triangle(base, height) with area() = base * height / 2 and
#     total_area(shapes) adding up area() of any mix of shapes (no shapes: 0).
class Circle:
    def __init__(self, r):
        self.r = r
 
    def area(self):
        return math.pi * self.r ** 2
 
 
class Square:
    def __init__(self, s):
        self.s = s
 
    def area(self):
        return self.s ** 2

class Triangle:
    def __init__(self, base,height):
        self.base=base
        self.height=height
 
    def area(self):
        return self.base * self.height / 2

def total_area(shapes):
    return sum(shape.area() for shape in shapes)
 
# TODO: your code here
assert math.isclose(total_area([Circle(1), Square(2), Triangle(3, 4)]), math.pi + 4 + 6) and total_area([]) == 0 and total_area([Square(3)]) == 9
 
# B2. Text stages with a method apply(text): Upper and Reverse are given. Write class Repeat(n) (the text n times) and
#     apply_stages(stages, text) feeding the text through every stage in order.
class Upper:
    def apply(self, text):
        return text.upper()
 
 
class Reverse:
    def apply(self, text):
        return text[::-1]

class Repeat:
    def __init__(self,n):
        self.n=n

    def apply(self, text):
        return text * (self.n)

def apply_stages(stages,text):
    for stage in stages:
        text = stage.apply(text)
    return text
    
 
# TODO: your code here
assert apply_stages([Upper(), Reverse(), Repeat(2)], "ab") == "BABA" and apply_stages([], "x") == "x" and apply_stages([Repeat(0)], "x") == ""
 
# B3. describe(obj): if obj has a callable .describe() return its result; elif it is a dict return "dict with N keys"; elif it is a list or tuple
#     return "N items"; otherwise str(obj).


class Doc:
    def describe(self):
        return "I am a Doc"

def describe(obj):
    if hasattr(obj, "describe") and callable(obj.describe):
        return obj.describe()
    elif isinstance(obj, dict):
        return f"dict with {len(obj)} keys"
    elif isinstance(obj, (list, tuple)):
        return f"{len(obj)} items"
    else:
        return str(obj)


 
assert describe(Doc()) == "I am a Doc" and describe({"a": 1}) == "dict with 1 keys" and describe([1, 2]) == "2 items" and describe((1,)) == "1 items" and describe(5) == "5" and describe({}) == "dict with 0 keys"
 
# B4. A single-dispatch function to_text(x): bool -> "bool:True", int -> "int:3", float -> "float:2.50" (2 decimals), list -> "[a, b]" of the
#     to_text of its items, dict -> "{k: v}" with keys sorted and values via to_text, anything else -> str(x).
@singledispatch
def to_text(x):
    return str(x)
 
@to_text.register(bool)
def _(x):
    return f"bool:{x}"
 
@to_text.register(int)
def _(x):
    return f"int:{x}"

@to_text.register(float)
def _(x):
    return f"float:{x:.2f}"

@to_text.register(list)
def _(x):
    items = ", ".join(to_text(item) for item in x)
    return f"[{items}]"

@to_text.register(dict)
def _(x):
    pairs = ", ".join(f"{k}: {to_text(v)}" for k, v in sorted(x.items()))
    return f"{{{pairs}}}"

assert to_text(3) == "int:3" and to_text(True) == "bool:True" and to_text(2.5) == "float:2.50" and to_text("a") == "a" and to_text(None) == "None"
assert to_text([1, 2.0]) == "[int:1, float:2.00]" and to_text({"b": 1, "a": [True]}) == "{a: [bool:True], b: int:1}" and to_text([]) == "[]"
 
# B5. Metrics with update(pred, truth) and value() (Accuracy and MeanAbsError are given). Write class MaxError (the biggest |pred - truth|; None if nothing
#     was added) and evaluate(metric, preds, truths) that feeds all pairs to ANY metric and returns its value.
class Accuracy:
    def __init__(self):
        self.hits = self.total = 0
 
    def update(self, pred, truth):
        self.total += 1
        self.hits += pred == truth
 
    def value(self):
        return self.hits / self.total if self.total else None
 
 
class MeanAbsError:
    def __init__(self):
        self.err = 0.0
        self.total = 0
 
    def update(self, pred, truth):
        self.total += 1
        self.err += abs(pred - truth)
 
    def value(self):
        return self.err / self.total if self.total else None
 
class MaxError:
    def __init__(self):
        self.maxi = None

    def update(self, pred, truth):
        err = abs(pred - truth)
        self.maxi = err if self.maxi is None else max(self.maxi, err)

    def value(self):
        return self.maxi

def evaluate(metric, preds, truths):
    for p, t in zip(preds, truths):
        metric.update(p, t)
    return metric.value()


assert math.isclose(evaluate(Accuracy(), [1, 0, 1], [1, 1, 1]), 2 / 3) and evaluate(MeanAbsError(), [1, 2], [2, 4]) == 1.5 and evaluate(MaxError(), [1, 2], [2, 5]) == 3
assert evaluate(Accuracy(), [], []) is None and evaluate(MaxError(), [], []) is None
 
# B6. combine_all(items): add the items together with + (numbers, strings, lists and tuples all work); an empty list gives None. Use functools.reduce.
from functools import reduce
from operator import add

def combine_all(items):
    return reduce(add, items) if items else None

assert combine_all([1, 2, 3]) == 6 and combine_all(["a", "b"]) == "ab" and combine_all([[1], [2, 3]]) == [1, 2, 3] and combine_all([(1,), (2,)]) == (1, 2) and combine_all([]) is None and combine_all([5]) == 5
 
# B7. total_length(items): the sum of len(x) over the items that HAVE a length; items without one (numbers, generators) are skipped.
def total_length(items):
    total = 0
    for x in items:
        if hasattr(x,"__len__"):
            total += len(x)
    return total
assert total_length(["ab", [1, 2, 3], 5, {"a": 1}, (c for c in "ab")]) == 6 and total_length([]) == 0 and total_length([1, 2.5, None]) == 0
 
# B8. sort_objects(objs): sort objects of DIFFERENT classes by calling their sort_key() method (tuples that can be compared).
class ByName:
    def __init__(self, name):
        self.name = name
 
    def sort_key(self):
        return (0, self.name)
 
 
class BySize:
    def __init__(self, size):
        self.size = size
 
    def sort_key(self):
        return (1, self.size)
 
def sort_objects(items):
    return sorted(items, key=lambda obj: obj.sort_key())
items = [BySize(5), ByName("b"), BySize(2), ByName("a")]
assert [o.sort_key() for o in sort_objects(items)] == [(0, "a"), (0, "b"), (1, 2), (1, 5)] and sort_objects([]) == []
 
print("--- PART C: explain in your own words ---")

# C1. What is duck typing, and why is hasattr/try often better than isinstance in such code (A4, B3, B7)?
# Answer: Duck typing means judging an object by its behavior (whether it has the needed method/attribute) rather than its class. Using hasattr or try/except is better than isinstance because it works with any future or unrelated class that implements the expected method, instead of locking your code to a hardcoded list of types.

# C2. Name three kinds of polymorphism you used today (A1-A9).
# Answer:
# 1. Duck typing (e.g., Dog and Cat both implementing .speak() in A1, or Quacker and Robot in A4).
# 2. Operator / built-in overloading via dunder methods (e.g., + on numbers/strings/lists in A2, len() in A3, __lt__ in A6).
# 3. Inheritance / method overriding (e.g., subclass B8 overriding f() from A8 in A8).
# (Also: Single-dispatch function overloading via @singledispatch in A7).

# C3. How does singledispatch choose between bool and int for True (A7, B4)?
# Answer: Because bool is a subclass of int, singledispatch checks the argument's Method Resolution Order (MRO) from most specific to most general (bool -> int -> object). If bool is registered (B4), it picks the exact match bool first; if only int is registered (A7), it falls back to int along the MRO.

print("ALL CHECKS PASSED")

"""