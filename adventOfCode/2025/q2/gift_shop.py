import os
from pathlib import Path
from typing import Generator

PATH = os.path.dirname(__file__)
DATA_FILE_NAME = "id_ranges.txt"
TEST_FILE_NAME = "test_file.txt"

def get_id_ranges() -> list[range]:
    ranges: list[range] = []
    data_file_path = Path(PATH, DATA_FILE_NAME)
    print(f"{data_file_path=}")
    with open(data_file_path, mode='r', encoding="UTF-8") as input_file:
        for line in input_file:
            line = line.strip()
            range_strs = line.split(",")
            for range_str in range_strs:
                start_str,end_str = range_str.split("-")
                start, end = int(start_str), int(end_str) + 1
                if start < 11:
                    start = 11  # we need at least 2 digits to check for repeats. "2" can't match, but "11" can
                ranges.append(range(start, end))
    return ranges


def print_max_range(ranges: list[range] | None = None):
    max_range = 0
    total_range_size = 0
    if not ranges:
        ranges = get_id_ranges()
    for range_ in ranges:
        max_range = max(max_range, range_.stop)
        total_range_size += range_.stop - range_.start + 1
    print(f"{max_range=}, {total_range_size=}")  # max_range=9191941338, total_range_size=2_593_184

def print_ranges(ranges: list[range]):
    for range_ in ranges:
        print(range_)
        
def generate_ids(r: range) -> Generator[str, None, None] :
    for num in r:
        yield str(num)

def is_invalid(id:str) -> bool:
    if len(id) % 2 != 0:
        return False
    mid_index = len(id) // 2
    first = id[:mid_index]
    second = id[mid_index:]
    #print(f"{id} {first=}, {second=}, {first == second=}")
    return first == second


def is_invalid3(id:str) -> bool:
    for window_size in range( (len(id) // 2) , 0, -1):
        for start_index in range(0, len(id)- window_size):
            first = id[start_index : start_index + window_size]
            if first[0] == '0':
                continue  # patterns cannot start with 0
            second = id[start_index + window_size : start_index + 2 * window_size]
            if first == second:
                return True
    return False

def is_invalid2(id:str) -> bool:
    # print(f"is_invalid2: {id=}, {len(id) // 2 + 1 = }")
    max_window_size = len(id) // 2
    # print(f"{max_window_size=}")
    for window_size in range(1, max_window_size + 1) :
        if len(id) % window_size != 0:
            continue  # can't match full windows in entire string.
        pattern = id[:window_size]
        for index in range(0, (len(id) // window_size) ):
            start_index = index * window_size
            end_index = start_index + window_size
            check = id[start_index:end_index]
            # print(f" {id=}: {window_size=}, {pattern=}, {index=}, {start_index=}, {end_index=}, {check=}")
        
            if check != pattern:
                # print(f"    break: ")
                break  # no match with this window size
    
        else:
            # print(f"{id=}: INVALID")
            return True
    
    return False
    

def invalid_ids(ranges: list[range]) -> list[str]:
    invalid_list = []
    for range_ in ranges:
        for id in generate_ids(range_):
            if is_invalid(id):
                invalid_list.append(id)
    return invalid_list

def invalid_ids2(ranges: list[range]) -> list[str]:
    invalid_list = []
    for range_ in ranges:
        for id in generate_ids(range_):
            if is_invalid2(id):
                invalid_list.append(id)
    return invalid_list

def main() -> None:
    ranges = get_id_ranges()
    print_ranges(ranges)
    print_max_range(ranges)  # max_range=9_191_941_338
    invalid = invalid_ids(ranges)
    print(invalid)
    total = sum(map( lambda s: int(s), invalid))
    print(f"{total=}")
    
    invalid2 = invalid_ids2(ranges)
    print(invalid2)
    total2 = sum(map( lambda s: int(s), invalid2))
    print(f"{total2=}")

if __name__ == '__main__':
    main()