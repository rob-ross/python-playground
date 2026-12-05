from collections import Counter


def load_program( file_name:str ) -> str :
    result: str = ""
    with (open(file_name, "r") as infile):
        s:str
        for s in infile:
            s = s.rstrip('\n')
            result += s
    return result

def part1(filename:str):
    prog: str = load_program(filename)
    print(f"program: {prog}")
    field:str = "roygbv"
    states: int = len(field)
    cur_state:int = 0
    distance:int = 0
    for c in prog:
        distance +=1
        cur_state = (cur_state + 1) % states
        while field[cur_state] != c:
            distance +=1
            cur_state = (cur_state + 1) % states
    
    print(f"distance traveled = {distance}")
    
field:str = "roygbv"
states: int = len(field)

def longest_path_color(start:str, c:Counter) :
    if c[start] :
        return start
    
    index = field.index(start)
    while c[field[index]] == 0:
        index = (index + states - 1 ) % states
    
    return field[index]
        
    
    
def part2(filename):
    prog: str = load_program(filename)
    print(f"program: {prog}")
    c:Counter[str] = Counter(prog)
    print(f"counter: {c.most_common()}")
    


    cur_state:int = 0
    distance:int = 0
    
    red_dist = c["r"] * 6
    distance += red_dist
    c["r"] = 0
    
    while c.total():
        next_color = longest_path_color(field[cur_state], c)
        print(f"next_color: {next_color}")
        distance +=1
        cur_state = (cur_state + 1) % states
        while field[cur_state] != next_color:
            distance +=1
            cur_state = (cur_state + 1) % states
        
        if c[next_color] > 1:
            distance += (c[next_color] -1 ) * states
            
        c[next_color] = 0

    print(f"distance traveled = {distance}")





if __name__ == '__main__':
    # part1("test1.txt")
    # part1("test2.txt")
    # part1("test3.txt")
    # part1("test4.txt")
    # part1("program.txt")
    
    part2("q2/test1.txt")
    part2("q2/test2.txt")
    part2("q2/test3.txt")
    part2("q2/test4.txt")
    part2("program.txt")