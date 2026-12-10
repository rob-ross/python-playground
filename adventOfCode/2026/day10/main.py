"""
Advent of Code 2026
Day 10 
"""
from math import sqrt
from typing import TypeAlias


class Coordinate:
    r:int
    c:int
    
    def __init__(self, r:int, c:int) -> None:
        super().__init__()
        self.r = r
        self.c = c
    
    def __repr__(self)->str:
        return f"Coordinate(r={self.r}, c={self.c})"        
    
    def subtract(self, subtrahend: "Coordinate") -> "Coordinate":
        """Compute self - subtrahend and return result."""
        return Coordinate(self.r - subtrahend.r, self.c - subtrahend.c)
    
    def add(self, addend: "Coordinate") -> "Coordinate":
        """Compute self + addend and return result."""
        return Coordinate(self.r + addend.r, self.c + addend.c)
    
    def distance(self, other:"Coordinate") -> float:
        a = self.r - other.r
        b = self.c - other.c
        return sqrt( a*a + b*b )
    
    def to_tuple(self) -> tuple[int,int]:
        return (self.r,self.c)
    
    def __format__(self, format_spec: str):
        f = f"({self.r},{self.c})"
        return format(f, format_spec)
    
        
    @classmethod
    def from_tuple(cls, pos:tuple[int,int]):
        return Coordinate(pos[0], pos[1])


class Shelter:
    id:int
    pos: Coordinate
    full: bool
    goal_for:"Robot|None"
    
    sequence_: int = 0
    
    def __init__(self, row:int, col:int) -> None:
        super().__init__()
        self.id = Shelter.sequence_
        Shelter.sequence_ += 1
        self.pos = Coordinate(row,col)
        self.full = False
        self.goal_for = None
        
    def __repr__(self)->str:
        return f"Shelter(id:{self.id}, pos:{self.pos}, full:{self.full})"


class Robot:
    id:int
    start_pos:Coordinate
    cur_pos: Coordinate
    steps:int
    goal:Shelter|None
    grid:list[list[str]]

    sequence_: int = 0

    def __init__(self, row:int, col:int, grid:list[list[str]]) -> None:
        super().__init__()
        self.id = Robot.sequence_
        Robot.sequence_ += 1
        self.start_pos = Coordinate(row,col)
        self.cur_pos = Coordinate(row,col)
        self.steps = 0
        self.goal = None
        self.grid = grid
        
    def __repr__(self)->str:
        return f"Robot(id:{self.id}, pos:{self.cur_pos}, steps:{self.steps})"
    
    
    def move(self, new_row, new_col):
        cur= self.cur_pos
        self.grid[cur.r][cur.c] = '.'
        self.grid[new_row][new_col] = '@'
        self.cur_pos = Coordinate(new_row, new_col)
        


class Region:
    rows:int
    cols:int
    grid:list[list[str]]
    shelters:list[Shelter]
    robots:list[Robot]
    
    def __init__(self, grid:list[str]) -> None:
        super().__init__()
        self.grid = [list(row) for row in grid]
        self.rows = len(grid)
        self.cols = len(grid[0])
        shelters = []
        robots = []
        for row in range(self.rows):
            for col in range(self.cols):
                if grid[row][col] == 'S':
                    shelters.append(Shelter(row, col))
                if grid[row][col] == '@':
                    robots.append(Robot(row, col, self.grid))
                    
        self.shelters = shelters            
        self.robots = robots
        
    def print_grid(self):
        print(f"\nRegion:  {self.rows} x {self.cols}, #shelters: {len(self.shelters)}, #robots: {len(self.robots)}")
        for row in range(self.rows):
            for col in range(self.cols):
                c = self.grid[row][col]
                for r in self.robots:
                    if (row,col) == r.cur_pos.to_tuple():
                        c = 'R'
                print(f"{c}", end="")
            print("")
        
def print_regions(regions: list[Region]):
    for i, region in enumerate(regions):
        print(f"\nregion {i}: {region.rows} x {region.cols}")
        for row in region.grid:
            print(row)

def load( file_name:str ) -> list[Region]:
    result: list[Region] = []
    buffer: list[str] = []
    with (open(file_name, "r") as infile):
        for s in infile:
            if s == '\n':
                result.append(Region(buffer))
                buffer = []
                
            else:
                s = s.rstrip('\n')
                buffer.append(s)
    
    # last region
    result.append(Region(buffer))
    return result

def find_closest_shelter(region:Region, robot:Robot) -> Shelter:
    grid = region.grid
    # todo check if this Robot is in the region?
    robot_loc = robot.cur_pos
    dist:float = 1000.0
    closest:Shelter
    for s in region.shelters:
        if s.goal_for is not None:
            continue
        # distance formula
        shelter_loc = s.pos
        d = robot_loc.distance(shelter_loc)
        if d < dist:
            dist = d
            closest = s
    
    return closest
    
point: TypeAlias =  tuple[int,int]
        
def find_shelter(robot:Robot, reg:Region):
    ...
    
    # are we at the goal? If so record steps took, return
    
    # not at goal:
    # from current location, determine next position
    # don't move into # or @. Simpler: only move to '.'
    
    # can we move? is there a free path from our location to an adjacent
    # non-visited tile?
    
    # yes we can move:
    # if multiple paths are possible from current location, 
    # first try moving down before moving across or up. 
    # move to new position. add cell to visited set. increment step counter
    # or, we don't need a step counter if we just count the positions on the
    # stack when we reach our goal. That records our path as well.

    # no we can't move. we have to backtrack
    # start popping locations until we arrive at one with a choice to move
    # top of loop. We will take another path by looking at the visited set
    # and choosing the next non-visited choice
    start:point = robot.cur_pos.to_tuple()
    goal:point = robot.goal.pos.to_tuple()
    path_stack: list[point] = [start]
    visited: set[point] = {start} # I think we need to add start to this set?
    grid = reg.grid
    
    def can_move_to(pos:point) -> bool:
        return grid[pos[0]][pos[1]] in ('.', 'S') and pos not in visited
            
    
    def next_move(pos:point)->point | None:
        r = pos[0]
        c = pos[1]
        if can_move_to( (r + 1, c)):
            return r + 1, c  # move South
        if can_move_to( (r, c + 1)):
            return r, c + 1  # move East
        if can_move_to( (r, c - 1)):
            return r, c - 1  # move West 
        if can_move_to( (r - 1, c )):
            return r - 1, c  # move North 
        
        return None
        

    # current position is the top of the stack
    while len(path_stack) > 0 and path_stack[-1] != goal:
        p = next_move(path_stack[-1])
        if p is not None :
            visited.add(p)
            path_stack.append(p)
            robot.move(*p)
            # reg.print_grid()
        else:
            # backtrack
            while len(path_stack) > 1:
                p = path_stack.pop()  # should we stop one short of empty? Leave start on the stack?
                
                robot.move(*path_stack[-1])
                
                if next_move(path_stack[-1]) is not None:
                    break
            
            if len(path_stack) == 1 and next_move(path_stack[-1]) is None:
                # back at the start and no moves available to us. exit out
                print(f"NO PATH TO SHELTER FOUND FOR {robot}")
                return
    
    if len(path_stack) > 0 and path_stack[-1] == goal:
        robot.goal.full = True
        robot.cur_pos = robot.goal.pos
        robot.steps = len(path_stack) - 1
    else:
        ...
        # do we report the error?
        print(f"NO PATH TO SHELTER FOUND FOR {robot}")
    
    

def calc_robot_moves(r: Region) -> int:
    ...
    # display closest shelter to each robot
    # print(f"shelters in region {r}")
    # for s in r.shelters:
    #     print(f"{s}")
    # print(f"\nclosest shelters:")
    
    for robot in r.robots:
        s = find_closest_shelter(r, robot)
        # as a heuristic, each Robot claims the closest unclaimed shelter
        robot.goal = s
        s.goal_for = robot
        
        find_shelter(robot, r)
        print(f"{robot} : {s}")
        

def part1(file_name: str):
    regions = load(file_name)
    # print_regions(regions)
    product:int = 1
    for i, region in enumerate(regions):
        print(f"Region {i}:")
        calc_robot_moves(region)
        step_sum:int = 0
        for robot in region.robots:
            step_sum += robot.steps
        product *= step_sum
    print(f"final product: {product}")

def main():
    # part1("q1/test1.txt")
    part1("q1/map.txt")


if __name__ == '__main__':
    main()