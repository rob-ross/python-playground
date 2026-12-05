
def print_map(map:list[str], map_name:str):
    width = height = len(map)

    print(f"bc {map_name}: {width} x {height}")
    for s in map:
        print(s)

def load( file_name:str ) -> list[str] :
    result: list[str] = []
    with (open(file_name, "r") as infile):
        for s in infile:
            s = s.rstrip('\n')
            result.append(s)
    print_map( result, file_name)
    return result




def is_square(x, y, size, map:list[str]):
    # print(f"checking y:{y},x:{x}, size:{size} ", end="")
    if map[y][x] == '#' and map[y+size][x] == '#' and map[y][x+size]=='#' and map[y+size][x+size]=='#':
        return True
    return False
    
    

def part1_prev(file_name:str):
    map = load(file_name)
    max_width = max_height = len(map)
    print(f"max_width = {max_width}")
    square_counter:int = 0
    for y in range(max_width - 2 ):
        for x in range(max_width - 2):
            width = min(max_width - x, max_width - y) 
            for cur_width in range(width):
                if is_square(x, y, cur_width, map):
                    square_counter += 1
    
        
    print(f"\nfound {square_counter} squares.\n")

def part1(file_name:str):
    map = load(file_name)
    max_width = max_height = len(map)
    print(f"max_width = {max_width}")
    square_counter:int = 0
    
    for width in range(2, max_width + 1):
        print(f"checking width={width}")
        for y in range(max_width - width + 1):
            for x in range(max_width - width + 1 ):
                if is_square(x, y, width -1, map):
                    square_counter += 1
    
    
    print(f"\nfound {square_counter} squares.\n")


def part2(file_name:str):
    # these maps contain tilted (non-axis-aligned) squares whose corners sit on integer grid points.
    
    map_ = load(file_name)
    points:list[tuple[int, int]] = []
    point_set: set[tuple[int,int]] = set()
    unique_squares: set[ tuple[ tuple[int,int], tuple[int,int], tuple[int,int], tuple[int,int] ] ] = set()
    # store each square corner point in a list
    for r in range(len(map_)):
        for c in range(len(map_)):
            if map_[r][c] == '#':
                points.append( (r,c) )
                point_set.add( (r, c) )
                # print(f"appending {r,c}")
    square_counter: int = 0
    for i in range(len(points) - 1):
        r1, c1 = points[i]
        for j in range(i+1, len(points)):
            r2, c2 = points[j]
            dr = r2 - r1 
            dc = c2 - c1
            if (r1 - dc, c1 + dr) in point_set and (r2 - dc, c2 + dr) in point_set:
                sqr_points:tuple[ tuple[int,int], tuple[int,int], tuple[int,int], tuple[int,int] ]
                
                sqr_points = ((r1,c1), (r2,c2), (r1 - dc, c1 + dr), (r2 - dc, c2 + dr) )
                p1, p2, p3, p4 = sorted(sqr_points)
                unique_squares.add((p1, p2, p3, p4))
                
                square_counter += 1
        
    print(f"\n{square_counter=}")
    print(f"found {len(unique_squares)} squares.\n")




if __name__ == '__main__':
    # part1("q1/test1.txt")
    # part1("q1/test2.txt")
    # part1("q1/test3.txt")
    # part1("q1/test4.txt")
    # part1("q1/test5.txt")
    # part1("q1/test6.txt")
    # part1("q1/test7.txt")
    # part1("q1/test8.txt")
    # part1("q1/test9.txt")
    # part1("q1/test10.txt")
    # part1("bc.txt")
    
    part2("q2/test1.txt")
    part2("q2/test2.txt")
    part2("q2/test3.txt")
    part2("q2/test4.txt")
    part2("q2/test5.txt")
    part2("q2/test6.txt")
    part2("q2/test7.txt")
    part2("q2/test8.txt")
    part2("map.txt")
    
    
    # part2()