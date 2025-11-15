#  File: tuples.py
#  Copyright (c) 2025 Robert L. Ross
#  All rights reserved.
#  Open-source license to come.
#  Created by: Robert L. Ross
#
from typing import Any

# testing assignment to a mutable member of a tuple
a: list[Any] = []

b = 1, "two", a
print(b)

try:
    print("b[0] = 3")
    b[0] = 3
except TypeError as e:
    print("TypeError: " , e)

# adding an element to a mutable variable in a tuple works
print("b[2].append(3)")
b[2].append(3)
print(b)

# updating a mutable field in a tuple works
print("b[2][0] = b[2][0] + 1")
b[2][0] = b[2][0] + 1
print(b)

# using += operator also works
b[2][0] += 7
print(b)


t = (1, 2, [30, 40])
print(t)

try:
    print(" t[2] += [50, 60]")
    t[2] += [50, 60]  # attempts to assign t[2] back to t[2]. even though same array, assignment fails.
except TypeError as e:
    print("TypeError: ", e)
    
# this should work to avoid the tuple assignment error:
t = (1, 2, [30, 40])
temp = t[2]
temp += [50, 60]  # in place add, modifies left list
print("temp += [50, 60] = ", temp)
print("t = ", t)  # tuple is no longer being mutated by final assignment to lhs


a = [1, 2]
savedA = a
b = [3, 4]
print(a)
print(b)
a += b
print("a += b:", a)
print("a is savedA :" ,a is savedA )

a = [1, 2]
b = [3, 4]
c = a + b
print("c = a + b: ", c, c is a)

d = dict()
d["one"] = 1
d["two"] = 2
print(type(d.values()))
print(d.values())

print(sum(d.values(), 0))