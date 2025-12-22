# module_importing1/bar.py
print(3, end="")

import module_importing1.foo

def do(stuff: module_importing1.foo.Stuff) -> str:
    return stuff.__class__.__name__
