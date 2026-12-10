
def load( file_name:str ) -> list[list[str]]:
    result: list[str] = []
    with (open(file_name, "r") as infile):
        for s in infile:
            s = s.rstrip('\n')
            result.append(s)
    board = [list(row) for row in result]
    
    # print(f"traces {result}")
    return board

NORTH = 1
EAST  = 2
SOUTH = 3
WEST  = 4

# for each Trace type, create a set of possible traces to the N, E, S, and W. 
vertical_north   = { '|', 'F', '7' }    # can appear above a vertical trace
vertical_east    = { '|', 'F', 'L' }
vertical_south   = { '|', 'L', 'J' }
vertical_west    = { '|', '7', 'J' }

horiz_north = { '-', 'L', 'J' }
horiz_east =  { '-', '7', 'J'}
horiz_south = { '-', 'F', '7' }
horiz_west  = { '-', 'F', 'L' }

all_traces = {'|', '-', 'F', '7', 'L', 'J'}

follow_traces: dict[str, dict[int, set[str]]] = {
    '|':{ NORTH: vertical_north, EAST: vertical_east,  SOUTH: vertical_south, WEST: vertical_west },
    '-':{ NORTH: horiz_north,    EAST: horiz_east,     SOUTH: horiz_south,    WEST: horiz_west },
    'F':{ NORTH: horiz_north,    EAST: horiz_east,     SOUTH: vertical_south, WEST: vertical_west },
    '7':{ NORTH: horiz_north,    EAST: vertical_east,  SOUTH: vertical_south, WEST: horiz_west },
    'L':{ NORTH: vertical_north, EAST: horiz_east,     SOUTH: horiz_south,    WEST: vertical_west },
    'J':{ NORTH: vertical_north, EAST: vertical_east,  SOUTH: horiz_south,    WEST: horiz_west },
    '#':{ NORTH: horiz_north,    EAST: vertical_east,  SOUTH: horiz_south,    WEST: vertical_west},
    
    '.': { NORTH: all_traces,
           EAST:  all_traces,
           SOUTH: all_traces,
           WEST:  all_traces
           },
    
    # empty trace represents a tile outside the edge of the board
    '': { NORTH: horiz_north, EAST: vertical_east, SOUTH: horiz_south, WEST: vertical_west }
}

def solve_cell(board: list[list[str]], row:int, col:int):
    rows = len(board)
    cols = len(board[0])
    if row < 0 or row > rows - 1 or col < 0 or col > cols - 1:
        return
    
    cur_trace = board[row][col]
    if cur_trace == '.':
        north_trace = board[row-1][col] if row > 0 else ''
        east_trace = board[row][col + 1] if col < cols - 1 else ''
        south_trace = board[row+1][col] if row < rows - 1  else ''
        west_trace = board[row][col - 1] if col > 0 else ''
        
        possible_north = follow_traces[north_trace][SOUTH]
        possible_east = follow_traces[east_trace][WEST]
        possible_south = follow_traces[south_trace][NORTH]
        possible_west = follow_traces[west_trace][EAST]
        
        intersection = (
            possible_north.intersection(possible_east).
            intersection(possible_south).intersection(possible_west))
        
        if len(intersection) == 1:
            # if more than one, selection is ambiguous. 
            board[row][col] = intersection.pop()
            # we just deduced a trace. This may affect cells we already visited but could
            # not determine a trace for. If the cell above this new trace is '.', try to
            # deduce it again
            if west_trace == '.':
                # the previous trace is blank, so 
                # try it again in case the new trace affects it now
                solve_cell(board, row, col - 1)
            
            if north_trace == '.':
                solve_cell(board, row - 1, col - 1)
                solve_cell(board, row - 1, col )
                solve_cell(board, row - 1, col + 1)                


def deduce_traces(board: list[list[str]]) -> list[list[str]]:
    rows = len(board)
    cols = len(board[0])
    
    board_changed: bool = True
    limit = 100  # max 100 times for now
    iter_count:int = 0
    while iter_count < limit  and board_changed:
        board_changed = False
        for row in range(rows):
            for col in range(cols):
                cur_trace = board[row][col]
                solve_cell(board, row, col)
                if cur_trace != board[row][col]:
                    board_changed = True
        iter_count += 1
    
    print(f"deduce_trace ran {iter_count} times")  # 7,963,537,566
    return board

def calc_print_time(board: list[list[str]]) -> int:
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


def part1(file_name: str):
    board = load(file_name)
    board = deduce_traces(board)
    time_us = calc_print_time(board)
    print(f"To print {file_name} takes {time_us} microseconds")
    
    

if __name__ == '__main__':
    part1("mainboard.txt")    