from dataclasses import dataclass

from typing import Any

import timeit

import re

from textwrap import dedent

import os

from pathlib import Path

PATH = os.path.dirname(__file__)
DATA_FILE_NAME = "data.txt"
TEST_FILE_NAME = "test_file.txt"

def load_raw(file_name):
    """
    The file has two distinct sections, a list of shapes and a list of regions.
    Each shape starts with a number followed by a colon, like `0:`, 
    followed by one or more lines defining the shape. A "#" character is part of the shape and "." is not. So shapes
    have irregular boundaries. But we note in both the test and prod input files, the area of each shape is 3x3
    
    Example shape definition:
    0:
    #.#
    ###
    #.#

    """
    data_file_path = Path(PATH, file_name)
    print(f"{data_file_path=}")
    
    data= ""
    with open(data_file_path, mode='r', encoding="UTF-8") as input_file:
        data = input_file.read()
    return data
    
def extract_shapes(raw_data: str) ->list[list[str]] :
    shape_re = r"\d:\n(?:[#.]{3}\n){3}\n"
    shape_pattern: re.Pattern  = re.compile(shape_re)
    shapes: list[list[str]] = []
    
    match: re.Match[str] | None = shape_pattern.match(raw_data)
    next_start_pos = 0
    while match:
        shape_str = match.group()
        shape_str = "\n".join(shape_str.strip().split()[1:])
        shapes.append(shape_str.split())
                
        next_start_pos = match.span()[1]   
        match = shape_pattern.match(raw_data, pos=next_start_pos)
    
    return shapes

@dataclass
class Region:
    width: int
    height: int
    shape_counts: list[int]
    

def extract_regions(raw_data:str) -> list[Region]:
    """Example region data:
    12x5: 1 0 1 0 2 2
    """
    region_re = r"(?P<width>\d+)x(?P<height>\d+): (?P<shapes>[\d ]+)"  
    region_pattern = re.compile(region_re)
    regions: list[Region] = []
    

    next_start_pos = 0
    match: re.Match[str] | None = region_pattern.search(raw_data, pos=next_start_pos)
    while match:
        # print(match)
        width = match.group("width")
        height = match.group("height")
        shapes_str = match.group("shapes")
        
        region = Region( int(width), int(height), [ int(count_str) for count_str in shapes_str.split() ])
        regions.append(region)
        
        next_start_pos = match.span()[1]
        # print(f"{next_start_pos=}, remainder={raw_data[next_start_pos:]}")
        match = region_pattern.search(raw_data, pos=next_start_pos)
    
    return regions



# regex pattern to match a shape definition:
shape_re = r"\d:\n(?:[#.]{3}\n){3}\n"    
def t_re() -> None:
    region_re = r"(?P<width>\d+)x(?P<height>\d+):"
    region_pattern = re.compile(region_re)

    test_region = dedent(""" 42x43: 54 37 28 24 29 24\n4x4: 0 0 0 0 2 0\n""")
    print(f"'{test_region}'")

    match: re.Match[str] | None = region_pattern.match(test_region)
    next_start_pos = 0
    while match:
        print(match)
        shape_str = match.group()
        print(f"{shape_str=}, {match.pos=}, {match.span()}")
        
        next_start_pos = match.span()[1]
        remaining_str = test_region[next_start_pos:]
        print(f"string from {next_start_pos=}, '{remaining_str=}'")
        
        match = region_pattern.match(test_region, pos=next_start_pos)
        
    
    print(f"\n{region_pattern.findall(test_region)=}")
    
    
    print(f"\nusing re.findall...")    
    matches = re.findall(region_re, test_region)    
    for match in matches:        
        print(f"{match=}")
    

def t_timings():
    set_10_000 = set(range(10_000))
    print(timeit.timeit('x in set_10_000', 'set_10_000 = set(range(10_000)); x=2', number=10_000_000))
    # 0.34637118270620704
    print(timeit.timeit('x in r', 'set_10_000 = set(range(10_000)); x, r = 2, set_10_000', number=10_00_000))
    # 0.02861654292792082
    
    extra_super_long_variable_name_to_test_if_it_is_really_just_the_length_of_the_name_affecting_this_test = set(range(10_000_000))
    print(timeit.timeit('x in extra_super_long_variable_name_to_test_if_it_is_really_just_the_length_of_the_name_affecting_this_test', 'extra_super_long_variable_name_to_test_if_it_is_really_just_the_length_of_the_name_affecting_this_test = set(range(10_000)); x=2', number=10_000_000))
    
def part1(file_name) -> None:
    raw = load_raw(file_name)
    shapes = extract_shapes(raw)
    regions = extract_regions(raw)
    
    # for shape in shapes:
    #     print(shape)    
    # for region in regions:
    #     print(region)
    
    # simple algorithm. Iterate through regions. For each region
    # 1 calculate its area
    # 2 calculate the area required for each shape in the region and sum them
    # 3 if sum of required shape areas <= region area, the shapes all fit.
    
    valid_region_count = 0
    
    #pre-calculate each shape area. Special case: they are all 3x3=9 for this problem
    SHAPE_AREA = 9
    
    for region in regions:
        region_area = region.width * region.height
        shape_areas = map(lambda x: x*SHAPE_AREA, region.shape_counts)
        total_shape_areas = sum(shape_areas)
        if total_shape_areas <= region_area:
            valid_region_count += 1
            print(f"{region_area=}, {total_shape_areas=}, SHAPES ALL FIT")
        else:
            print(f"{region_area=}, {total_shape_areas=}, **SHAPES DO NOT ALL FIT**")
    
    
    print(f"{valid_region_count} regions can fit all shapes.")
    
   

def main():
    part1(DATA_FILE_NAME)
    
if __name__ == '__main__':
    main()
    # t_timings()
    # t_re()
    