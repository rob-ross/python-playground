import os
from copy import copy
from pathlib import Path

PATH = os.path.dirname(__file__)
DATA_FILE_NAME = "data.txt"
TEST_FILE_NAME = "test_file.txt"

def load():
    
    data_file_path = Path(PATH, TEST_FILE_NAME)
    print(f"{data_file_path=}")
    
    diagram: list[list[str]] = []
    with open(data_file_path, mode='r', encoding="UTF-8") as input_file:
        for line in input_file:
            line = line.strip()
            diagram.append([c for c in line])
    
    return diagram
            
def pipeline_example():
    """
    This function demonstrates a pipeline using map and filter,
    and the more Pythonic list comprehension.
    """
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    
    # Using map and filter
    result_map_filter = list(map(lambda x: x**2, filter(lambda x: x % 2 == 0, numbers)))
    
    # Using a list comprehension (more Pythonic)
    result_list_comp = [x**2 for x in numbers if x % 2 == 0]
    
    print(f"Original numbers: {numbers}")
    print(f"Result of map/filter pipeline: {result_map_filter}")
    print(f"Result of list comprehension: {result_list_comp}")

def print_diagram(diagram):
    for row in diagram:
        for c in row:
            print(c, end="")
        print()
     
def trace_beam(diagram):
    d: list[list[str]] = []
    for row in diagram:
        d.append(copy(row))
    
    entry_col = d[0].index("S")
    print(f"{entry_col=}")
    d[1][entry_col] = "|"  # start of beam
    
    for row_index in range(2, len(d)):
        for col_index in range(0, len(d[row_index])):
            if d[row_index][col_index] == "^" and d[row_index -1][col_index] == "|":
                # a beam has hit a splitter, draw lines on either side
                left_index = col_index -1
                right_index = col_index + 1
                if left_index >=0 and d[row_index][left_index] != "^":
                    d[row_index][left_index] = "|"
                if right_index < len(d[row_index]) and d[row_index][right_index] != "^":
                    d[row_index][right_index] = "|"
            if d[row_index][col_index] == "." and d[row_index -1][col_index] == "|":
                d[row_index][col_index] = "|"
        
    
    return d
 
def count_beam_splits(d) -> int:
    num_splits = 0
    for row_index in range(2, len(d)):
        for col_index in range(0, len(d[row_index])):
            if d[row_index][col_index] == "^" and d[row_index-1][col_index] == "|":
                num_splits +=1
    return num_splits
    
def count_quantum_beam_splits(d) -> int:
    num_splits = 0
    for row_index in range(3, len(d), 2):
        for col_index in range(0, len(d[row_index])):
            if d[row_index][col_index] == "|":
                num_splits +=1
    
    return num_splits

def count_quantum_beam_splits2(d) -> int:
    num_splits = 0
    for row_index in range(2, len(d), 2):
        for col_index in range(0, len(d[row_index])):
            if d[row_index][col_index] == "|":
                num_splits +=1
    
    return num_splits
            
    
def part1() -> None:
    diagram = load()
    traced_diagram = trace_beam(diagram)
    print_diagram(diagram)
    print()
    print_diagram(traced_diagram)
    print(f"num splits = {count_beam_splits(traced_diagram)}")  #num splits = 1660
    
    quantum_splits = count_quantum_beam_splits2(traced_diagram)
    print(f"{quantum_splits=}")  #INCORRECT quantum_splits=3081
 


def part2() -> None:
    pass


if __name__ == '__main__':
    part1()
    # pipeline_example()