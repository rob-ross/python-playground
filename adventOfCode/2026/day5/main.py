from itertools import  product

from typing import Callable


TRACE: bool = False
total_iterations:int = 0

def load( file_name:str ) -> list[str] :
    result: list[str] = []
    with (open(file_name, "r") as infile):
        for s in infile:
            s = s.rstrip('\n')
            result = s.split(" ")
            
    print(f"buttons: {result}")            
    return result


class Button:
    label:str
    num:int
    replacement:int
    action_func: Callable[["Button", str], str]
    
    def __init__(
            self, label:str,
            num: int,
            action_func: Callable[["Button", str], str],
            replacement:int = 0) -> None:
        
        self.label = label
        self.num = num
        self.action_func = action_func
        self.replacement = replacement
        
    def __repr__(self) -> str:
        return self.label
        
def num_action(btn:Button, cur_screen:str) -> str:
    """When pressed, appends btn.num to the displayed value."""
    if cur_screen == '0':
        return str(btn.num)
    else:
        return cur_screen + str(btn.num)

def multiply_action(btn:Button, cur_screen:str) -> str:
    """When pressed, multiplies the displayed value by btn.num"""
    return str( int(cur_screen) * btn.num)

def divide_action(btn:Button, cur_screen:str) -> str:
    """When pressed, divides the displayed value by btn.num, rounded down."""
    return str( int(int(cur_screen) // btn.num ))  

def replace_action(btn:Button, cur_screen:str) -> str:
    """When pressed, replaces all instances of btn.num in 
    the displayed value with btn.replacement"""
    if cur_screen == "0":
        return str(btn.replacement)
    else:
        return cur_screen.replace(str(btn.num), str(btn.replacement))

def oct_action(btn:Button, cur_screen:str) -> str:
    """When pressed, replaces the displayed value with the digits of 
    its octal representation"""
    return f"{int(cur_screen):o}"

def bksp_action(btn:Button, cur_screen:str) -> str:
    """When pressed, removes the rightmost digit of the displayed value."""
    if len(cur_screen) == 1:
        return "0"
    else:
        return cur_screen[:-1]



def make_buttons(button_list:list[str] ):
    buttons:dict[str, Button] = {}
    for bstr in button_list:
        if bstr.startswith('[*'):
            buttons[bstr] = Button(bstr, int(bstr[2]), multiply_action)
        elif bstr.startswith('[/'):
            buttons[bstr] = Button(bstr, int(bstr[2]), divide_action)
        elif bstr == "[oct]":
            buttons[bstr] = Button(bstr, 0, oct_action)
        elif bstr == "[bksp]":
            buttons[bstr] = Button(bstr, 0, bksp_action)
        elif "->" in bstr:
            buttons[bstr] = Button(bstr, int(bstr[1]), replace_action, int(bstr[4]))
        else:
            buttons[bstr] = Button(bstr, int(bstr[1]), num_action)
    
    return buttons
    

def part1(filename:str):
    button_list:list[str] = load(filename)
    buttons:dict[str, Button] = make_buttons(button_list)
    
   
    number_set:set[int] = set()
    
    for r in range(4):
        for btns in product(buttons, repeat=r):
            current_screen:str = "0"    
            print(f"permuting: {btns}")
            for btn in btns:
                current_screen = buttons[btn].action_func(buttons[btn], current_screen)
            number_set.add(int(current_screen))  # add result of button pushes
            print(f"unique results: {number_set}")
    
    print(f"unique results: {number_set}")
    print(f"sum: {sum(number_set)}")

# this didn't work out. Too many nested calls. I re-wrote it below as an iteration with my own stack
# also, this method never actually calculated anything! lol. However, it *was* 3:30 am and I was tired. :)
def part2_recurse2(buttons:dict[str, Button], cur_screen:str, number_set:set[int]):
    if len(cur_screen) > 4:
        return
    
    number_set.add(int(cur_screen))
    print(f"part2_recurse2: {number_set=}")

    for btn in buttons:
        next_screen = buttons[btn].action_func(buttons[btn], cur_screen)
        part2_recurse2(buttons,  next_screen, number_set)
        
    
    return

def part2_iterative(buttons: dict[str, Button], cur_screen: str,
                    number_set: set[int]):
    stack = [cur_screen]
    visited = set()
    
    while stack:
        screen = stack.pop()
        
        if len(screen) > 4 or screen in visited:
            continue
        
        visited.add(screen)
        number_set.add(int(screen))
        
        for btn in reversed(list(buttons.values())):
            next_screen = btn.action_func(btn, screen)
            stack.append(next_screen)
            
def part2(filename:str):
    button_list:list[str] = load(filename)
    buttons:dict[str, Button] = make_buttons(button_list)
    
    number_set:set[int] = set()
    current_screen:str = "0"
    part2_iterative(buttons, current_screen, number_set)

    print(f"{len(number_set)} unique results: {number_set}")
    print(f"sum: {sum(number_set)}")    

def main():
    ...
    # part1("q1/test1.txt")
    # part1("q1/microwave_buttons.txt")

    # part2("q1/test1.txt")
    part2("q1/microwave_buttons.txt")
    
if __name__ == '__main__':
    main()

