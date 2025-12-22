import antigravity

import time


def sleep_task(duration: float):
    now = time.time()
    threshold = now + duration
    while now < threshold:
        v = yield 42
        now = time.time()
    
def bar():
    v = yield from sleep_task(0.1)
    print(f"bar.v = {v}")
    return 123  # this is implemented as `raise StopIteration(123)`

def foo():
    value = yield from bar()
    print(f"foo value: {value}")
    return value  # this is implemented as `raise StopIteration(value)`

def main():
    gen = foo()
    print(next(gen))  # must start the generator
    while True:
        try:
            print(gen.send(666))
            #print(next(gen)) # only returns *yielded* items, not a *returned* item
            time.sleep(.01)
        except StopIteration as ex:
            print(ex.value)
            break
    
if __name__ == '__main__':
    main()