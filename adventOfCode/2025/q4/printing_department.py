import os
from copy import copy
from pathlib import Path

PATH = os.path.dirname(__file__)
DATA_FILE_NAME = "paper_roll_map.txt"
TEST_FILE_NAME = "test_file.txt"

def load_paper_roll_map() -> list[list[str]]:
    paper_roll_map: list[list[str]] = []
    
    data_file_path = Path(PATH, DATA_FILE_NAME)
    print(f"{data_file_path=}")
    with open(data_file_path, mode='r', encoding="UTF-8") as input_file:
        for line in input_file:
            line = line.strip()
            paper_roll_map.append([c for c in line])
            
    return paper_roll_map

def print_map(paper_map: list[list[str]]) -> None:
    for row in paper_map:
        print("".join(row))


def find_neighboring_indices(x: int, y: int, rolls: list[list[str]]):
    neighbors: list[tuple[int,int]] = []
    for row_index in range(y-1, y+2):
        for col_index in range(x-1, x+2):
            if row_index == y and col_index == x:
                continue
            if  row_index < 0 or row_index > len(rolls) - 1 :
                continue
            if col_index < 0 or col_index > len(rolls[row_index]) -1:
                continue
            # if rolls[row_index][col_index] == '@':
            neighbors.append( (row_index, col_index))
    
    return neighbors
                
                


def find_lonely_rolls(rolls: list[list[str]]) -> list[list[str]]:
    # initialize output grid
    lonely_grid: list[list[str]] = []
    for row in rolls:
        lonely_grid.append(copy(row))
    for row_index in range(0, len(rolls)):
        for col_index in range (0, len(rolls[row_index])):
            if rolls[row_index][col_index] == '.':
                continue
            neighbor_indices = find_neighboring_indices(col_index, row_index, rolls)
            # if row_index == 0 and col_index < 4:
            #     print(f"neighbors of {row_index},{col_index}: {neighbor_indices}")
            neighbor_count = 0
            for neighbor_x, neighbor_y in neighbor_indices:
                if rolls[neighbor_x][neighbor_y] == "@":
                    neighbor_count += 1
            if neighbor_count < 4:
                lonely_grid[row_index][col_index] = "x"
    return lonely_grid
    
def count_lonely_rolls(lonely_rolls: list[list[str]] ) -> int:
    total_count = 0
    for row in lonely_rolls:
        total_count += sum( [1 for c in row if c.lower()=="x"])
    
    return total_count


def clear_removed_rolls(lonely_rolls: list[list[str]]) ->  list[list[str]]:
    for row in lonely_rolls:
        for col_index in range(0, len(row)):
            if row[col_index] == "x":
                row[col_index] = "."
                
    return lonely_rolls


def remove_all_possible_rolls(rolls: list[list[str]]) -> int:
    total_rolls_removed = 0
    lonely_rolls = rolls
    while True:
        lonely_rolls = find_lonely_rolls(lonely_rolls)
        rolls_removed = count_lonely_rolls(lonely_rolls)
        if rolls_removed == 0:
            break
        print(f"\nRemove {rolls_removed} of paper:")
        total_rolls_removed += rolls_removed
        
        print_map(lonely_rolls)
        clear_removed_rolls(lonely_rolls)
        # print("\nclearing removed rolls...")
        # print_map(lonely_rolls)

    return total_rolls_removed

def part1() -> None:
    paper_roll_map = load_paper_roll_map()
    print_map(paper_roll_map)
    solution = find_lonely_rolls(paper_roll_map)
    print()
    print(f"solution:")
    print_map(solution)
    print(f"total free rolls: {count_lonely_rolls(solution)}")

def part2() -> None:
    paper_roll_map = load_paper_roll_map()
    print("Initial state:")
    print_map(paper_roll_map)
    total_rolls_removed  = remove_all_possible_rolls(paper_roll_map)
    print(f"\n{total_rolls_removed=}")
    
def main() -> None:
    pass
    # part1()
    part2()
    
if __name__ == '__main__':
    main()