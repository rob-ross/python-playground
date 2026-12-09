from collections import defaultdict, namedtuple
from functools import cache
from math import sqrt
from typing import Iterable

class Coordinate:
    r:int
    c:int
    
    def __init__(self, r:int, c:int) -> None:
        super().__init__()
        self.r = r
        self.c = c
        
    def subtract(self, subtrahend: "Coordinate") -> "Coordinate":
        """Compute self - subtrahend and return result."""
        return Coordinate(self.r - subtrahend.r, self.c - subtrahend.c)
        
    def add(self, addend: "Coordinate") -> "Coordinate":
        """Compute self + addend and return result."""
        return Coordinate(self.r + addend.r, self.c + addend.c)
    
    
    def __format__(self, format_spec: str):
        f = f"({self.r},{self.c})"
        return format(f, format_spec)


class IntGrid:
    """Model an N by N square grid of unique int cells."""
    grid: list[list[int]]
    origin: Coordinate
    
    def __init__(self, grid: list[list[int]], origin: Coordinate) -> None:
        super().__init__()
        self.grid = grid
        self.origin = origin


    def display_grid(self, highlight:dict[int,int] | None = None ) :
        if highlight is None:
            highlight = {}
        
        color_esc = "\033[3{}m{}\033[0m"
        # **Escape Syntax** 8-standard colors: `\033[30m`–`\033[37m` (standard foreground),
        
        def format_node(node: int, alignment: str) -> str:
            formatted = format(node, alignment)
            if node in highlight:
                fore_color = highlight[node]
                return color_esc.format(fore_color, formatted)
            else:
                return formatted
        
        print(f"\ngrid: r:{len(self.grid)} x c:{len(self.grid[0])}, origin:{self.origin}")
        for row in range(len(self.grid)):
            # print a column 
            
            # first node in self.grid has no preceding edges
            print(f"{format_node(self.grid[row][0], '^5')}-", end="")
            for col in range(1, len(self.grid[row]) - 1):
                print(f"-{format_node(self.grid[row][col], '-^5')}-", end="")
            print(f"-{format_node(self.grid[row][-1], '^5')}")
            
            # print the edges between columns
            if row < len(self.grid) - 1:
                print(f"{'|':^5} ", end="")
                for col in range(1, len(self.grid[row])):
                    print(f" {'|':^5} ", end="")
                print("")

    @cache
    def coordinate_for_node_id(
            self,
            node_num:int ) -> Coordinate:
        """Return the coordinate for the node id. This adds the grid's offset, so the top-left
        node may not start at 0,0
        Slow O(N^) algorithm for now, mediated by using @cache"""
        for row in range(len(self.grid)):
            for col in range(len(self.grid[row])):
                if self.grid[row][col] == node_num:
                    return Coordinate(row,col).add(self.origin)
        
        return Coordinate(-666, -666)        
        
    @classmethod        
    def build_grid(
            cls, 
            connection_map:   defaultdict[int, set[int]],  
            connection_stats: defaultdict[int, set[int]] ) -> "IntGrid":        
        """
        First pick a node with 2 connections. This is a corner. This becomes the 
        initial anchor point of the first line. We'll arbitrarily call it pos 0,0.
        Walk its connections. The first will be placed to its right on the same line.
        The second connection starts a new line below it. 
        On line one, find the connections to element 2. It should have 3 connections. 
        We want to keep choosing the number with 3 connections, until we find one with 2
        connections. This is the rightmost corner of the first line. 
        We then iterate down vertically to find the numbers for the left side, then the right side,
        then the bottom row. 
        Then we fill in the rows between the top and bottom and sides.
        As we iterate unseen cells, we look up and to the left and find these nodes' common connection. 
        That is the value for the cell. 
        """
        print(f"corner nodes: {connection_stats[2]}")
        
        current_node = list(connection_stats[2])[0] # pick one
        grid:list[list[int]] = []
        grid.append([current_node])
        top_line_index = 0
        # build top row
        # choose one of the corner's 2 connections for its right neighbor
        next_node = next(iter(connection_map[current_node]))
        while next_node != -1:
            grid[top_line_index].append(next_node)
            # prune this connection
            prune_connection(current_node, next_node, connection_map)
            # try to find the node connected to next_node with 2 connections
            current_node = next_node
            next_node = find_node_with_n_connections(current_node, 3, connection_map)
        
        # corner        
        next_node = find_node_with_n_connections(current_node, 2, connection_map)
        grid[top_line_index].append(next_node)
        
        print(f"first line: {grid[0]}")
        
        cur_node_left = grid[0][0]
        cur_node_right = grid[0][-1]
        next_node_left = find_node_with_n_connections(cur_node_left, 3, connection_map)
        next_node_right = find_node_with_n_connections(cur_node_right, 3, connection_map)
        
        row_length = len(grid[0])
        while next_node_left != -1:
            grid.append( [ 0 for i in range(row_length)])
            grid[-1][0] = next_node_left
            grid[-1][-1] = next_node_right
            prune_connection(cur_node_left, next_node_left, connection_map)
            prune_connection(cur_node_right, next_node_right, connection_map)
            cur_node_left = next_node_left
            cur_node_right = next_node_right
            next_node_left = find_node_with_n_connections(cur_node_left, 3, connection_map)
            next_node_right = find_node_with_n_connections(cur_node_right, 3, connection_map)
        
        # last row
        next_node_left = find_node_with_n_connections(cur_node_left, 2, connection_map)
        next_node_right = find_node_with_n_connections(cur_node_right, 2, connection_map)
        grid.append( [ 0 for i in range(row_length)])
        grid[-1][0] = next_node_left
        grid[-1][-1] = next_node_right
        
        # finally, fill in the interior columns from 1 to size-2
        # each 
        for row_index in range(1, len(grid)):
            for col_index in range(1, len(grid[row_index]) - 1 ):
                a = grid[row_index-1][col_index]
                b = grid[row_index][col_index-1]
                next_node = find_common_node(a,b, connection_map)
                grid[row_index][col_index] = next_node
                prune_connection(a, next_node, connection_map)
                prune_connection(b, next_node, connection_map)
    

        return IntGrid(grid, Coordinate(0,0))
    
    def translate_grid(
            self,
            anchor_local:Coordinate, 
            anchor_correct:Coordinate, 
            transform_rule) -> "IntGrid":
        ...
        grid_size = len(self.grid)
        c1 = translate_coordinate(Coordinate(0,0), anchor_local, anchor_correct, transform_rule )
        c2 = translate_coordinate(Coordinate(0,grid_size - 1),  anchor_local, anchor_correct, transform_rule )
        c3 = translate_coordinate(Coordinate(grid_size - 1,0), anchor_local, anchor_correct, transform_rule )
        c4 = translate_coordinate(Coordinate(grid_size - 1,grid_size - 1), anchor_local, anchor_correct, transform_rule )
        smallest_row = min( c1.r, c2.r, c3.r, c4.r)
        smallest_col = min( c1.c, c2.c, c3.c, c4.c)
        offset = Coordinate(smallest_row, smallest_col)
        new_grid = [ [ 0 for i in range(grid_size)] for j in range(grid_size) ]
        print(f"new_grid len:{len(new_grid)}")
        
        for row in range(grid_size):
            for col in range(grid_size):
                tc = translate_coordinate(Coordinate(row,col), anchor_local, anchor_correct, transform_rule)
                tc = tc.subtract(offset)
                new_grid[tc.r][tc.c] = self.grid[row][col]
        
        
        
        return IntGrid(new_grid, offset)

def load( file_name:str ) -> list[str] :
    result: list[str] = []
    with (open(file_name, "r") as infile):
        for s in infile:
            s = s.rstrip('\n')
            result.append(s)
    
    # print(f"instruction manual: {result}")
    return result

def make_connection_data( instructions:list[str]) -> defaultdict[int, set[int]]:
    connection_map: defaultdict[int, set[int]] = defaultdict(set)

    for s in instructions:
        connection:list[str] = s.split("-")
        head_num: int = int(connection[0] )
        connection = connection[1].split(",")
        
        for sn in connection:
            n: int = int(sn)            
            # add both sides of the connection so we can look them up independently
            connection_map[head_num].add( n )
            connection_map[n].add(head_num)
            
    max_num:int = max(connection_map.keys())
    min_num:int = min(connection_map.keys())
    number_count = len(connection_map)
    print(f"num unique numbers: {number_count}, min:{min_num}, max:{max_num}, grid size:{sqrt(number_count)} ")
    # num unique numbers: 1681, min:1, max:2026, grid size:41.0        
    return connection_map

def make_connection_stats(connection_map: defaultdict[int, set[int]]) -> defaultdict[int, set[int]]:
    connection_stats: defaultdict[int, set[int]] = defaultdict(set)
    for key, value in connection_map.items():
        num_cons:int = len(value)
        connection_stats[num_cons].add(key)
    
    # for k,v in connection_stats.items():
    #     print(f"{k} connections: {len(v)} numbers")
        
    return connection_stats    

def remove_nodes( connection_map: defaultdict[int, set[int]], nodes: Iterable[int]):
    ...
    for n in nodes:
        ...
        # we have to remove n from the map, and also remove it from every 
        # value set in the map
        connection_set = connection_map[n]
        for k in connection_set:
            # remove n from its value set
            connection_map[k].remove(n)
        
        # remove n entirely
        connection_map.pop(n)

def prune_connection(a:int, b:int, connections: defaultdict[int, set[int]]):
    connections[a].remove(b)
    connections[b].remove(a)
    if len(connections[a]) == 0:
        connections.pop(a)
    if len(connections[b]) == 0:
        connections.pop(b)

def find_node_with_n_connections(
        cur_node:int, num_connections:int, connections: defaultdict[int, set[int]]) -> int :
    ...
    """from node number `cur_node`, find a connected node with `num_connections`
    connections"""
    for node in connections[cur_node]:
        if len(connections[node]) == num_connections:
            return node
    
    return -1 # shouldn't happen in a complete data set
    
def find_common_node(a:int, b:int, connections: defaultdict[int, set[int]]):
    ...
    """For the given two nodes, find the node connected to both of them"""
    intrsec = connections[a].intersection(connections[b])
    assert len(intrsec) == 1
    return next( iter(intrsec))


def part1(file_name: str):
    """
    possible algo: find corners and their connections
    their connections will have 3 connections each. These are the side lengths
    any connection they have with a number with 3 connections is on the same line.
    any connections to a number with 4 connections is in the interior.
    from the corners, find the outside edge of the grid. 
    once you have found all the numbers on the corners and edges, remove these numbers
    from the data set, i.e., prune them. What remains is now a smaller grid.
    repeat the above steps with the smaller grid data
    when just one number remains, that's the center number!"""
    
    connection_map = make_connection_data(load(file_name))
    connection_stats = make_connection_stats(connection_map)
    while len(connection_map) > 1 :
        remove_nodes(connection_map, connection_stats[2])
        remove_nodes(connection_map, connection_stats[3])
        connection_stats = make_connection_stats(connection_map)
        
    print(f"{len(connection_map)=}, center = { [*connection_map.keys() ] }")

def get_transform_rule(diffs:list[tuple[Coordinate, Coordinate]]) -> int:
    """
    Candidate  Transformed difference
    1               (dr, dc)
    2               (dr, −dc)
    3               (−dr, dc)
    4               (−dr, −dc)
    5               (dc, dr)
    6               (dc, −dr)
    7               (−dc, dr)
    8               (−dc, −dr)
"""
    ...
    valid_rule_nums: list[set[int]] = []
    
    # check the 8 possible orientations based on the signs and values of the local vs correct coordinates
    for coords in diffs:
        r1:int = coords[0].r  # local
        c1:int = coords[0].c
        r2:int = coords[1].r  # correct
        c2:int = coords[1].c
        
        valid_rule_nums.append(set())
        valid_set = valid_rule_nums[-1]
        if r2 == r1 and c2 == c1:
            valid_set.add(1)
        if r2 == r1 and c2 == -c1:
            valid_set.add(2)
        if r2 == -r1 and c2 == c1:
            valid_set.add(3)
        if r2 == -r1 and c2 == -c1:
            valid_set.add(4)
        if r2 == c1 and c2 == r1:
            valid_set.add(5)
        if r2 == c1 and c2 == -r1:
            valid_set.add(6)
        if r2 == -c1 and c2 == r1:
            valid_set.add(7)            
        if r2 == -c1 and c2 == -r1 :
            valid_set.add(8)   

    final_rules = set(valid_rule_nums[0])
    for s in valid_rule_nums:
        final_rules = final_rules.intersection(s) 
    
    # if multiple rules work we pick one. 
    return final_rules.pop()

def translate_coordinate(local_coord: Coordinate, anchor_local:Coordinate, anchor_correct:Coordinate, transform_rule):
    """
    Algorithm 1: find any node’s correct coordinate
    Given a local coordinate (r, c):
    1. Subtract the anchor’s local coordinate: (dr, dc) = (r − anchor_local.r, c − anchor_local.c).
    2. Apply the orientation rule: (dr, dc) → transform_rule -> transformed
    3. Add the anchor’s correct coordinate (r + anchor_correct.r, c + anchor_correct.c).
    """

    local_adjusted: Coordinate = local_coord.subtract(anchor_local)
    transformed = local_adjusted
    match transform_rule:
        case 2:
            transformed = Coordinate(local_adjusted.r, -local_adjusted.c)
        case 3:
            transformed = Coordinate( -local_adjusted.r, local_adjusted.c)
        case 4:
            transformed = Coordinate(-local_adjusted.r, -local_adjusted.c)
        case 5:
            transformed = Coordinate(local_adjusted.c, local_adjusted.r)
        case 6:
            transformed = Coordinate(local_adjusted.c, -local_adjusted.r)
        case 7:
            transformed = Coordinate(-local_adjusted.c, local_adjusted.r)
        case 8:
            transformed = Coordinate(-local_adjusted.c, -local_adjusted.r)        
    
    correct_coord = transformed.add(anchor_correct)
    return correct_coord
    
    

def part2(file_name: str):
    connection_map = make_connection_data(load(file_name))
    connection_stats = make_connection_stats(connection_map)
    
    grid = IntGrid.build_grid(connection_map, connection_stats)
    
    print(f"connection_map: {connection_map}")
    grid.display_grid({1:2,2:2,3:2})

    
    # coordinates for ids 1,2,3
    nodes_of_interest = [1,2,3]
    local_points: dict[int, Coordinate] = {}
    for node in nodes_of_interest:
        local_points[node] = grid.coordinate_for_node_id(node)
        
    # for test1.txt
    correct_points  = { 
        1: Coordinate(11, 20), 
        2: Coordinate(10,22), 
        3: Coordinate(12,20),
    }
    
    # for instruction_manual.txt
    correct_points_  = {
        1: Coordinate(47, 30),
        2: Coordinate(29,59),
        3: Coordinate(56,35),
    }

    # table header
    header_ln = f"{'Node':4} | {'Local':^11} | {'Correct':^11} | {'Local subtract from node 1':^22} | {'Correct subtract from node 1':^22}"
    under_ln = "-" * len(header_ln)
    print(f"{header_ln}\n{under_ln}")
    
    loc_node_1 = local_points[1]
    cor_node_1 = correct_points[1]
    
    def print_one_line( i:int):
        col1 = f"{i:1}:"
        col2 = f"({local_points[i].r:4},{local_points[i].c:4})"
        col3 = f"({correct_points[i].r:4},{correct_points[i].c:4})"
        col4 = f"{ local_points[i].subtract(loc_node_1) :22}"
        col5 = f"{correct_points[i].subtract(cor_node_1):22}"
        ln = f"{col1:4} | {col2:11} | {col3:11} | {col4} | {col5}"
        print(ln)
    
    for i in range(1,4):
        print_one_line(i)
    
    # get applicable transformation rules
    diffs:list[tuple[Coordinate, Coordinate]] = []
    for i in range(2,4):
        diffs.append(( 
            local_points[i].subtract(loc_node_1), 
            correct_points[i].subtract(cor_node_1)
        ))
    
    rule = get_transform_rule(diffs)
    
    tc = translate_coordinate(grid.coordinate_for_node_id(2026), loc_node_1, cor_node_1, rule)
    print(f"correct coordinate for node 2026: {tc}")
    
    new_grid = grid.translate_grid(loc_node_1, cor_node_1, rule)
    new_grid.display_grid()

# example: node 7: (   2,   0), anchor is node 1 local:(1,2) correct:(11.20)
# 1 (r - 1, c - 2) == (2 - 1, 0 - 2) == (1, -2)
# 2 apply (dr, dc) → (dr, −dc) == (1, 2)
# 3 (1 + 11, 2 + 20) == (12, 22)

# example: node 2026: (  26,  26), anchor is node 1 local:(27,36), correct:(47,  30)
# 1 (r - 27, c - 36) == (26 - 27, 26-36) == (-1, -10)
# 2 apply rule: (-1, 10)
# 3 ( -1 + 47, 10 + 30) == (46, 40)


"""
num unique numbers: 1681, min:1, max:2026, grid size:41.0 
4 connections: 1521 numbers
3 connections: 156 numbers
2 connections: 4 numbers"""  

# 2 connections are the outside corners
# 3 connections are the sides of the outer grid
# 4 connections are in the middle.




def main():
    ...
    # part1("q1/test1.txt")
    part1("q1/instruction_manual.txt")
    
    part2("q1/test1.txt")
    # part2("q1/test2.txt")
    # part2("q1/instruction_manual.txt") # Your puzzle answer was 46,40.


if __name__ == '__main__':
    main()