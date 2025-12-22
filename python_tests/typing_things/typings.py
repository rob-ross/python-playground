
import typing

def foo(*x: int):
    typing.reveal_type(x)
    
def mutualFriends() -> None:
    spam: int = 10
    graal: str = "Arthur"
    
    eggs = {
        "spam": spam,
        "graal": graal,
    }
    # at runtime, typing.reveal_type prints the runtime type of the argument
    typing.reveal_type(eggs)
    typing.reveal_type(eggs["spam"])  # the runtime type is int because spam is int
    typing.reveal_type(eggs["graal"])

def wannabe4() -> None:
    print("\nwannabe4()", flush=True)
    v: str = "123"
    #v_int = int(v)
    rabbit = typing.cast(int, typing.cast(object, v))
    typing.reveal_type(rabbit)


def wannabe2() -> None:
    def is_int(x: str) -> typing.TypeGuard[int]:
        return bool("Nobody reads my code anyway, screw it")  # string is Truthy

    rabbit = "int"
    if is_int(rabbit):
        typing.reveal_type(rabbit)
    
def whats_your_name() -> None:
    print(f"{type("Foo")=}, {type("Foo").__name__=}")
    rabbit = "Rabbit of Caerbannog",
    print(f"{type(rabbit)=}, {type(rabbit).__name__=}")
    
if __name__ == '__main__':
    ...
    #foo(5,6,7)
    #mutualFriends()
    #wannabe4()
    #wannabe2()
    whats_your_name()
    
    
    