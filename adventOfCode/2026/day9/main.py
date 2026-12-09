from enum import Enum


def load( file_name:str ) -> list[list[str]]:
    result: list[str] = []
    with (open(file_name, "r") as infile):
        for s in infile:
            s = s.rstrip('\n')
            result.append(s)
    board = [list(row) for row in result]
    # print(f"traces {result}")
    return board

def calc_print_time(board: list[list[str]]) -> int:
    """
    base print times:
    | takes 2 microseconds to print.
    - takes 3 microseconds to print.
    F takes 5 microseconds to print.
    7 takes 7 microseconds to print.
    L takes 11 microseconds to print.
    J takes 13 microseconds to print.
    to find the actual print time of a tile, you need to multiply 
    the base print time by the tile's position factor.
    The position factor starts at 1; it goes up by 1 for each tile between this tile and the top edge of the board,
     and it goes up by 1000 for each tile between this tile and the left edge of the board.
    """
    base_times: dict[str, int] = { '|':2, '-':3, 'F':5, '7':7, 'L':11, 'J':13, '.':0, '#':0}
    total_time_us = 0
    rows = len(board)
    cols = len(board[0])
    for row in range(rows):
        for col in range(cols):
            pos_factor_col = col * 1000
            pos_factor_row = 1 + row 
            pos_factor = pos_factor_col + pos_factor_row
            total_time_us += base_times[board[row][col]] * pos_factor
            
    return total_time_us


NORTH = 1
EAST  = 2
SOUTH = 3
WEST  = 4

def deduce_traces(board: list[list[str]]) -> list[list[str]]:
    rows = len(board)
    cols = len(board[0])
    
    # for each Trace, create a set of possible traces to the N, E, S, and W. 
    empty: set[str] = set()
    follow_traces: dict[str, dict[int, set[str]]] = {
        '|':{ NORTH: {'|', 'F', '7'}, EAST: {'|','F', 'L'},    SOUTH: { '|', 'L', 'J'},  WEST: {'|', '7', 'J'}},
        '-':{ NORTH: {'-','L','J'},   EAST: {'-', '7', 'J'},   SOUTH: {'-', 'F', '7'},   WEST: {'-', 'F', 'L'}},        
        'F':{ NORTH: {'L','-', 'J'},  EAST: {'-', '7', 'J'},       SOUTH: { '|', 'L', 'J'},  WEST: {'|','7', 'J'}},
        '7':{ NORTH: {'-','L', 'J'},  EAST: {'|', 'F', 'L'},   SOUTH: { '|', 'L', 'J'},  WEST: {'-', 'F', 'L'}},
        'L':{ NORTH: {'|', 'F', '7'}, EAST: {'-', '7', 'J'},   SOUTH: {'-', 'F', '7'},   WEST: {'|', '7', 'J'}},
        'J':{ NORTH: {'|','F', '7'},  EAST: {'|', 'F', 'L'},   SOUTH: {'-', 'F', '7'},   WEST: {'-', 'F', 'L'}},
        '#':{ NORTH: {'-', 'L', 'J'}, EAST: { '|', 'F', 'L' }, SOUTH: {'-', 'F', '7', }, WEST: {'|', '7', 'J'}},
        
        '.': { NORTH: {'|', '-', 'F', '7', 'L', 'J'}, 
               EAST:  {'|', '-', 'F', '7', 'L', 'J'}, 
               SOUTH: {'|', '-', 'F', '7', 'L', 'J'}, 
               WEST:  {'|', '-', 'F', '7', 'L', 'J'} 
        },
        
        '': { NORTH: {'-', 'L', 'J'}, EAST: {'|', 'F', 'L' }, SOUTH: {'-','F', '7'}, WEST: {'|', '7', 'J'} }
    }
    
    # for any cell r, c, take the intersection of its: 
    # North cell's SOUTH traces,
    # East cell's WEST traces
    # South cell's NORTH traces 
    # West cell's EAST traces
    

    board[0][0]           = 'F'  # top left
    board[0][cols-1]      = '7'  # top right
    board[rows-1][0]      = 'L'  # bottom left
    board[rows-1][cols-1] = 'J'  # bottom right
    
    row:int = 0
    col:int = 0
    while row < rows:
        col = 0
        while col < cols:
            cur_trace = board[row][col]
            if cur_trace == '.':
                ...
                north_trace = board[row-1][col] if row > 0 else ''
                east_trace = board[row][col + 1] if col < cols - 1 else ''
                south_trace = board[row+1][col] if row < rows - 1 else ''
                west_trace = board[row][col - 1] if col > 0 else ''
                
                possible_north = follow_traces[north_trace][SOUTH]
                possible_east = follow_traces[east_trace][WEST]
                possible_south = follow_traces[south_trace][NORTH]
                possible_west = follow_traces[west_trace][EAST]
                
                intesec = possible_north.intersection(possible_east).intersection(possible_south).intersection(possible_west)
                if len(intesec) == 1:
                    # if more than one, selection is ambiguous. 
                    board[row][col] = intesec.pop()
                    if west_trace == '.':
                        # we just updated the current trace, and the previous is blank, so 
                        # try it again in case the new trace affects it now
                        col -= 1
                        continue
                    
            col += 1
            
        row +=1
    return board
    
def print_board(board: list[list[str]]):
    for row in board:
        for c in row:
            print(f"{c}", end="")
        print("")

def part1(file_name: str):
    board = load(file_name)
    board = deduce_traces(board)
    print_board(board)
    time_us = calc_print_time(board)
    print(f"To print {file_name} takes {time_us} microseconds")
    
def main():
    ...
    # part1("q1/test1.txt")
    # part1("q1/test1_solution.txt")  # 290521 microseconds
    # part1("q1/test2.txt")  # 50104 microseconds
    part1("q1/test3.txt")  # 1,498,081
    part1("q1/test3_solution.txt")  # 1,853,455 microseconds


# part1("q1/mainboard.txt.txt")




if __name__ == '__main__':
    main()