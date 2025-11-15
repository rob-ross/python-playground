#  File: StringIsCompare.py
#  Copyright (c) 2025 Robert L. Ross
#  All rights reserved.
#  Open-source license to come.
#  Created by: Robert L. Ross
#

import dis
from collections import namedtuple


def t_wrapper():
    from functools import cache, wraps
    
    def log(func):
        if getattr(func, "_log", False):
            return func
        
        @wraps(func)
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)
            print(result, end='')
            return result
        
        wrapper._log = True
        return wrapper
    
    @log
    @cache
    @log
    def foo(a):
        return a
    
    foo(1)
    foo(2)
    foo(1)


def t_tupleAssignment():
    #3
    """4"""
    a, b, c = [1, 2, 3]
    print(a, b, c)
    print(t_tupleAssignment.__doc__)


def t_small_numbers():
    a = 1
    b = 1
    if (a is b):
        print("A")
    else:
        print("B")
    
    a = 257
    b = 257
    if (a is b):
        print("C")
    else:
        print("D")
    
    a = int("-6")
    b = -6
    if (a is b):
        print("E")
    else:
        print("F")


if __name__ == '__main__':
    # t_tupleAssignment()
    t_small_numbers()

print()

class A():
    __num = 5
    
    def getNum(self):
        return self.__num
    
    def debug_attrs(self):
        print("Instance dict:", self.__dict__)
        print("Class dict keys:", [k for k in A.__dict__.keys() if 'num' in k])

a = A()
print("Before setting instance var:", a.getNum())  # Should be 5

a.__num = 4
print("After setting instance var:", a.getNum())   # Should be 4
a.debug_attrs()

# Check the mangled names directly:
print("Instance _A__num:", getattr(a, '_A__num', 'NOT FOUND'))
print("Class _A__num:", getattr(A, '_A__num', 'NOT FOUND'))


print(f"{a.getNum()}{len(a.__dict__)}{a.__num}")


import functools

def thrush(x, y): return y(x)

def add_5(x): return x + 5
def minus_10(x): return x - 10
def mul_2(x): return x*2

pipeline = [2, add_5, minus_10, mul_2]
print(functools.reduce(thrush, pipeline))