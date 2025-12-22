import os
from copy import copy
from pathlib import Path

PATH = os.path.dirname(__file__)
DATA_FILE_NAME = "ingredient_ids.txt"
TEST_FILE_NAME = "test_file.txt"

def load_ingredient_ids():
    # The file has two halves. The first half are id ranges, start-stop, inclusive, delimited by -
    # then a blank line
    # then a list of ingredient ids we need to check to see if they are fresh
    
    fresh_id_ranges: list[tuple[int,int]] = []
    ingredient_ids: list[int] = []
    
    data_file_path = Path(PATH, DATA_FILE_NAME)
    print(f"{data_file_path=}")
    with open(data_file_path, mode='r', encoding="UTF-8") as input_file:
        for line in input_file:
            line = line.strip()
            if not line:
                break
            start, end = line.split("-")
            fresh_id_ranges.append( (int(start), int(end)) )
        for line in input_file:
            # does this continue where it left off or start over?
            # yes!! It continues where it left off above
            line = line.strip()
            ingredient_ids.append(int(line))
    
    ingredient_ids.sort()
    # sort rages by start, so we may merge them more easily if required
    fresh_id_ranges.sort( key= lambda r: r[0] )
    
    return fresh_id_ranges, ingredient_ids


def is_fresh(id:int, ranges:list[tuple[int,int]]):
    """O(N), N is number of ranges in argument list"""
    for r in ranges:
        if id >= r[0] and id <= r[1]:
            return True
    return False

START = 0
STOP  = 1

def frt(t:tuple[int,int]) -> str:
    """Format a range tuple with thousands separators"""
    return f"(start={t[START]:>20_}, stop={t[STOP]:>20_})"

def merge_overlapping_ranges(ranges: list[tuple[int,int]]) -> list[tuple[int,int]]:
    """Assumes the argument list is sorted by start (tuple index 0) ascending"""
    print(f"original ranges: {len(ranges)=}, {ranges=}")

    merged_ranges: list[tuple[int,int]] = [ranges[0]]
    index = 1
    while index < len(ranges):
        previous_range = merged_ranges[-1]
        current_range = ranges[index]
        current_range_start = current_range[START]
        prev_range_end = previous_range[STOP]
        
        print("- - - - - - - - - - - - - - - - -")
        print(f"loop index={index}, previous_range:{frt(previous_range)}, current_range:{frt(current_range)}")
        print(f"{current_range_start > prev_range_end =}")
        print(f"{merged_ranges=}")
        if current_range_start > prev_range_end:
            merged_ranges.append(current_range)
            print(f"     appended current range: {current_range}")
            print(f"     {len(merged_ranges)=}, {merged_ranges=}")
            
            index += 1
            continue
        # this range overlaps previous range
        new_stop = max(previous_range[STOP], current_range[STOP] )
        new_range = ( previous_range[START], new_stop )

        print(f"     Merging previous_range:{frt(previous_range)} and current_range:{frt(current_range)} into {frt(new_range)}")
        merged_ranges[-1] = new_range
        print(f"     {len(merged_ranges)=}, {merged_ranges=}")
        index += 1
    
    return merged_ranges

def count_all_range_members(ranges: list[tuple[int,int]]) -> int:
    total = 0
    for r in ranges:
        total += (r[1] - r[0]) + 1
    
    return total
    
def verify_sort_order(ranges: list[tuple[int,int]] ) -> None:
    
    for index in range(1, len(ranges)):
        prev_index = index -1
        prev_range = ranges[prev_index]
        cur_range = ranges[index]
        print(f"{index:>3}: prev:{frt(prev_range)}, curr:{frt(cur_range)}")
        if prev_range[START] == cur_range[START]:
            print(f"     prev and current ranges have same start value. prev end={prev_range[STOP]:>20_}, cur end={cur_range[STOP]:>20_}")
        elif cur_range[START] >= prev_range[START] and cur_range[START] <= prev_range[STOP]:
            print(f"     current range starts within previous range. prev:{frt(prev_range)}, curr:{frt(cur_range)}")



def part1() -> None:
    ranges, ids = load_ingredient_ids()
    print(f"{ranges=}")
    print(f"{ids=}")
    fresh_ids: list[int] = []
    for id in ids:
        if is_fresh(id,ranges):
            fresh_ids.append(id)
        
    print(f"fresh ids: count={len(fresh_ids)}, {fresh_ids}")

def part2() -> None:
    ranges, ids = load_ingredient_ids()
    print(f"{ranges=}")

    ranges = merge_overlapping_ranges(ranges)
    print(f" * Merged: {len(ranges)=}, {ranges=}")
    print(f"total range ids: {count_all_range_members(ranges)}")  #  total range ids: 332156762033854
    # total range ids: 357907198933892
    #verify_sort_order(ranges)


if __name__ == '__main__':
    # part1()
    part2()