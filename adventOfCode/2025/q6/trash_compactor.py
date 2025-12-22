import math
import os
from pathlib import Path

PATH = os.path.dirname(__file__)
DATA_FILE_NAME = "math_worksheet.txt"
TEST_FILE_NAME = "test_file.txt"

def load_math_problems1():
    
    data_file_path = Path(PATH, DATA_FILE_NAME)
    print(f"{data_file_path=}")
    
    worksheet: list[list[str]] = []
    with open(data_file_path, mode='r', encoding="UTF-8") as input_file:
        for line in input_file:
            line = line.strip()
            worksheet.append(line.split())
    
    return worksheet

def load_worksheet2():
    data_file_path = Path(PATH, DATA_FILE_NAME)
    print(f"{data_file_path=}")
    
    worksheet: list[str] = []
    with open(data_file_path, mode='r', encoding="UTF-8") as input_file:
        for line in input_file:
            
            worksheet.append(line.replace("\n", ""))
    
    return worksheet

def part1() -> None:
    worksheet: list[list[str]]  = load_math_problems1()
    print(f"{worksheet=}")
    # convert columns to rows
    columns = [item for item in zip(*worksheet)]
    print(f"{len(columns)=}, {columns=}")
    total = 0
    for numbers in columns:
        op = numbers[-1]
        operands = [int(i) for i in numbers[:-1]]
        print(f"{op=}: {operands=}")
        if op == "*":
            ...
            total += math.prod(operands)
        else:
            total += sum(operands)
    
    print(f"{total=}")

def verify_worksheet(worksheet: list[str]):
    chars_in_first_line = len(worksheet[0])           
    print(f"line 0 has {chars_in_first_line} characters")
    
    for index, lines in enumerate(worksheet):
        if len(lines) != chars_in_first_line:
            print(f"line {index} has {len(lines)} characters, expected {chars_in_first_line}")

def part2() -> None:
    worksheet = load_worksheet2()
    print(f"{worksheet=}")
    verify_worksheet(worksheet)
    columns = len(worksheet[0])
    operations: list[list[int | str]] = []
    operands: list[int | str] = []
    row_index:int = 0
    for col_index in range(columns-1, -1, -1):
        new_number = ""
        for row_index in range(0, len(worksheet)-1):
            next_char = worksheet[row_index][col_index]
            if next_char.isdigit():
                new_number += next_char
        # print(f"{new_number=}")
        if new_number != "":
            operands.append(int(new_number))        
        last_char =  worksheet[row_index +1 ][col_index]        
        if last_char in ("*", "+"):            
            operands.append(last_char)
            operations.append(operands)
            operands = []
                    
    for op in operations:
        print(f"{op=}")
    
    # sum operations
    total = 0
    for op in operations:
        if op[-1] == "*":
            total += math.prod(op[:-1])
        else:
            total += sum(op[:-1])
    print(f"grand total of operations: {total}")

if __name__ == '__main__':
    part2()