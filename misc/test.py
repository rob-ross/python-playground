from collections import deque
import string

def t1():
    d: deque = deque()
    
    d.appendfront = d.appendleft
    
    d.appendfront(5)
    
    for i in d:
        print(f"i= {i}")
    
    
t1()    
str()