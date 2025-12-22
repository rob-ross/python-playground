# 1
class Eggs:
    object

# 2
class Parrot:
    """rabbit"""

# 3
class Monero:
    Eggs
    ...

# 4
# class Subscribe: -> None



if __name__ == '__main__':
    print(f"{type(object)=}")
    print(f"{type(Eggs)=}")