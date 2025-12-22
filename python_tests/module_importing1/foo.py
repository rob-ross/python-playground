# module_importing1/foo.py
print(2, end="")

import module_importing1.bar

class Stuff:
    pass

def display() -> None:
    stuff = Stuff()
    print(module_importing1.bar.do(stuff))
    
