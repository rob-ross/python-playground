#  File: hashing.py
#  Copyright (c) 2025 Robert L. Ross
#  All rights reserved.
#  Open-source license to come.
#  Created by: Robert L. Ross
#
class A:
    def __init__(self, value):
        self.val = value
    def __repr__(self):
        return f"A({self.val})"
    def __hash__(self):
        return hash(self.val)

class B:
    def __init__(self, value):
        self.val = value
    def __repr__(self):
        return f"B({self.val})"
    def __eq__(self, other):
        return isinstance(other, B) and self.val == other.val
    def __hash__(self):
        return hash(self.val)

print("--- Hashing and Equality Demo ---")
data_map = dict()

a = True
b = 1
# when comparing an int to a bool, only 0 and 1 return meaningful values.
# 0 == False
# 1 == True
# every other comparison always returns False
print(f"{0 == False = }")
print(f"{0 == True = }")
print(f"{1 == False = }")
print(f"{1 == True = }")
print(f"{2 == False = }")
print(f"{2 == True = }")

print(f"{bool(0) == False = }")
print(f"{bool(0) == True = }")
print(f"{bool(1) == False = }")
print(f"{bool(1) == True = }")
print(f"{bool(2) == False = }")
print(f"{bool(2) == True = }")
print(f"{bool(-1) == False = }")
print(f"{bool(-1) == True = }")


data_map[a] = 1
data_map[b] = 2

c = A(3)
d = A(3)
data_map[c] = 3
data_map[d] = 4

e = B(4)
f = B(4)
data_map[e] = 5
data_map[f] = 6

print("\n--- Dictionary Contents ---")
print(f"Sum of values: {sum(data_map.values())}")

for k,v in data_map.items():
    print(k, v)