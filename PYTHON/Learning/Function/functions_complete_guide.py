
# Python Functions - Complete Developer Guide (Condensed)
# ======================================================
# This file is a single-reference guide covering the major
# function concepts with comments and examples.

# -----------------------------
# 1. Basic Function
# -----------------------------
def greet():
    """Simple function"""
    print("Hello")

greet()


# -----------------------------
# 2. Parameters & Arguments
# -----------------------------
def add(a, b):
    return a + b
print(add(2,3))

# Positional / Keyword / Default
def intro(name, age=18):
    print(name, age)
intro("Alice")
intro(age=20, name="Bob")

# *args
# *args allows us to pass multiple positional arguments to a function.
def total(*nums):
    return sum(nums)
print(total(1,2,3,4))

# **kwargs
# **kwargs allows us to pass multiple keyword arguments to a function.
def profile(**data):
    for k,v in data.items():
        print(k, v)
profile(name="Rahul", city="Delhi")

# -----------------------------
# 3. Return
# -----------------------------
def calc(a,b):
    return a+b, a-b, a*b, a/b
print(calc(8,2))

# -----------------------------
# 4. Scope
# -----------------------------
x = 10
def demo():
    local = 5
    print("global:", x, "local:", local)
demo()

count = 0
def inc():
    global count
    count += 1
inc()
print(count)

# nonlocal
def outer():
    x = 1
    def inner():
        nonlocal x
        x += 1
    inner()
    return x
print(outer())

# -----------------------------
# 5. Recursion
# -----------------------------
def fact(n):
    if n <= 1:
        return 1
    return n * fact(n-1)
print(fact(5))

# -----------------------------
# 6. Lambda
# -----------------------------
square = lambda x: x*x
print(square(6))

# -----------------------------
# 7. First-class / Higher-order
# -----------------------------
def apply(func, value):
    return func(value)
print(apply(square, 7))

def make_multiplier(n):
    def mul(x):
        return x*n
    return mul
times3 = make_multiplier(3)
print(times3(5))

# -----------------------------
# 8. Decorator
# -----------------------------
def log(func):
    def wrapper(*args, **kwargs):
        print("Before")
        res = func(*args, **kwargs)
        print("After")
        return res
    return wrapper

@log
def hello(name):
    print("Hello", name)
hello("Developer")

# -----------------------------
# 9. Generator
# -----------------------------
def numbers():
    for i in range(3):
        yield i
for n in numbers():
    print(n)

# -----------------------------
# 10. map/filter/reduce
# -----------------------------
from functools import reduce
nums = [1,2,3,4]
print(list(map(lambda x:x*x, nums)))
print(list(filter(lambda x:x%2==0, nums)))
print(reduce(lambda a,b:a+b, nums))

# -----------------------------
# 11. Packing / Unpacking
# -----------------------------
vals = [2,4]
print(add(*vals))
d = {"name":"Sam","age":30}
intro(**d)

# -----------------------------
# 12. Mutable vs Immutable
# -----------------------------
def modify_list(lst):
    lst.append(100)
L=[1,2]
modify_list(L)
print(L)

def modify_int(n):
    n += 1
a=5
modify_int(a)
print(a)

# -----------------------------
# 13. Type Hints
# -----------------------------
def average(values:list[int])->float:
    return sum(values)/len(values)
print(average([10,20,30]))

# -----------------------------
# 14. Best Practices
# -----------------------------
# - Keep functions small.
# - One responsibility per function.
# - Prefer return over print.
# - Use type hints and docstrings.
# - Handle edge cases.
# - Avoid globals.
# - Reuse functions.
# - Write tests.

