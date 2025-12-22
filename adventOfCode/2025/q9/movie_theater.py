
"""
This is commonly referred to as:
Maximum-point rectangle
Maximum weight rectangle (with unit weights)
Maximum 2D orthogonal range (restricted to corners from the input)

"""
import itertools
from typing import Any, cast

import os
from pathlib import Path

PATH = os.path.dirname(__file__)
DATA_FILE_NAME = "data.txt"
TEST_FILE_NAME = "test_file.txt"

def load(file_name) -> list[tuple[int,int]]:
    """Data is comma separated x,y point coordinate, one per line
    """
    data_file_path = Path(PATH, file_name)
    print(f"{data_file_path=}")
    
    points: list[tuple[int,int]] = []
    with open(data_file_path, mode='r', encoding="UTF-8") as input_file:
        for line in input_file:
            line = line.strip()
            x, y = map(int, line.split(','))
            points.append( (x, y) )
    
    return points


def part1(points: list[tuple[int, int]]) -> int:
    """
    Finds the maximum possible area of a rectangle whose diagonal corners are
    chosen from the given set of points.

    This function iterates through all unique pairs of points, calculates the
    area of the rectangle they would form, and returns the maximum area found.
    """
    max_area = 0
    # Iterate through all unique pairs of points (i, j) 
    # this could be replaced with iter.combinations
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            p1 = points[i]
            p2 = points[j]

            width = abs(p1[0] - p2[0]) + 1
            height = abs(p1[1] - p2[1]) + 1
            area = width * height

            if area > max_area:
                max_area = area

    return max_area

def print_grid(grid: list[list[bool]] | list[int],
               width: int = 0,
               p1: tuple[int,int] | None = None, 
               p2: tuple[int,int] | None = None
               ) -> None:
    if isinstance(grid[0], int):
        for y, r in enumerate(grid):
            row: int = cast(int, cast(object, r))
            for col in range(0, width):
                bit_index: int = width - col - 1
                flag: int = row & int(2**bit_index)
                c = "X" if flag else "."
                if (col, y) in (p1, p2):
                    c = "+"
                print(c, end="")
            print()
    else:
        for y, line in enumerate(grid):
            line_cast = cast(list[bool], line)
            for x, b in enumerate(line_cast):
                c = "X" if b else "."
                if (x,y) in (p1, p2):
                    c = "+"
                
                print(c, end="")
            print()

def encode_grid_shape(grid: list[list[bool]]) :
    """Convert the bool elements in each row into a bit pattern where empty grid is a 0 and part of the shape is a 1"""
    bitmap_gid: list[int] = []
    width = len(grid[0]) # assumes every row is same length
    for row in grid:
        row_bits: int = 0
        for i, flag in enumerate(row):
            bit_index = width - i - 1
            if flag:
                row_bits |= 2 ** bit_index
        bitmap_gid.append(row_bits)
        
    return bitmap_gid    

def encode_rectangle(grid: list[list[bool]], p1: tuple[int, int] , p2: tuple[int, int] ) -> tuple[list[int], int]:
    (p1, p2 ) = sorted([p1,p2])  # smallest x point will come first.
    grid_width = len(grid[0])
    grid_height = len(grid)
    
    assert p1[0] <= p2[0], f"{p1=}, {p2=}"
    x_left  = p1[0]
    x_right = p2[0]
    
    if p1[1] > p2[1]:
        # p1 is above p2, "above" is closer to bottom of screen in these coordinates
        y_top = p1[1]
        y_bottom = p2[1]
    else:
        # p1 is below or at the same level as p2
        y_top = p2[1]
        y_bottom = p1[1]
    
    # we can normalize our coordinates now to 
    # (x_left, y_top), (x_right, y_bottom). 
    # these may not be actual points in the data set, but they are correct for width and height and location calculations.
    rect_width = x_right - x_left + 1
    rect_height = y_top - y_bottom + 1
    encoded_rectangle: list[int] = [ 0 << grid_width for c in range(grid_height)]
    for y in range(y_bottom, y_top + 1):
        for x in range(x_left, x_right + 1):
            bit_index  = grid_width - x - 1
            encoded_rectangle[y] |= int(2 ** bit_index)
                
    return encoded_rectangle, rect_width * rect_height


def fill_shape(points: list[tuple[int, int]]):
    """
    Creates a summed-area table (integral image) from the polygon defined by the points.
    The table allows for O(1) area queries of any rectangular region.
    """
    print("fill_shape")
    
    if not points:
        return [[]], [0]
        
    # 1. Determine grid dimensions
    # The grid must start at (0,0) to match the problem's coordinate space.
    min_x = 0
    min_y = 0

    max_x = max(p[0] for p in points) + 1
    max_y = max(p[1] for p in points) + 1
    
    width = max_x + 1
    height = max_y + 1
    
    # 2. Create a boolean grid and fill the polygon using a scan-line algorithm
    grid: list[list[bool]] = [[False for _ in range(width)] for _ in range(height)]

    
    # The polygon is defined by connecting points in order, plus a final edge back to the start
    all_edges = list(zip(points, points[1:] + [points[0]]))

    # Pass 1: Draw the polygon boundary onto the grid
    for p1, p2 in all_edges:
        x1, y1 = p1
        x2, y2 = p2
        if x1 == x2:  # Vertical line
            for y in range(min(y1, y2), max(y1, y2) + 1):
                grid[y - min_y][x1 - min_x] = True
        elif y1 == y2:  # Horizontal line
            for x in range(min(x1, x2), max(x1, x2) + 1):
                grid[y1 - min_y][x - min_x] = True


    # Pass 2: Fill the interior using a scan-line algorithm
    for y_grid in range(height):
        y_coord = y_grid + min_y
        intersections = []
        for p1, p2 in all_edges:
            # Check for vertical edges that cross the scan-line at y_coord
            if p1[0] == p2[0]: # It's a vertical edge
                if (p1[1] <= y_coord < p2[1]) or (p2[1] <= y_coord < p1[1]):
                    intersections.append(p1[0])
        
        intersections.sort()

        # Fill the grid row based on sorted intersections (even-odd rule)
        for i in range(0, len(intersections), 2):
            x_start = intersections[i]
            x_end = intersections[i+1]
            for x_coord in range(x_start, x_end):
                x_grid = x_coord - min_x
                if 0 <= x_grid < width:
                    grid[y_grid][x_grid] = True

    # 3. Create the summed-area table from the boole
    # an grid
    # We add padding to simplify calculations
    # sum_table: list[list[int]] = [[0 for _ in range(width + 1)] for _ in range(height + 1)]
    # for r in range(height):
    #     for c in range(width):
    #         sum_table[r+1][c+1] = int(grid[r][c]) + sum_table[r][c+1] + sum_table[r+1][c] - sum_table[r][c]
    
    print_grid(grid)      
    print(f"Printing encoded grid:")
    encoded_grid = encode_grid_shape(grid)
    print_grid(encoded_grid, width=len(grid[0]))
    return grid, encoded_grid

def rect_is_in_shape(rect, shape)-> bool:
    
    for rect_line, shape_line in zip(rect, shape):
        if (shape_line | rect_line) != shape_line:
            return False
    
    return True

def part2(points: list[tuple[int, int]]) -> int:
    """
    Finds the largest valid area. A rectangle is defined by two points from the list.
    Its area is the number of grid cells that are both inside the rectangle AND
    inside the polygon defined by the points.
    """
    # sum_table, min_x, min_y = _create_summed_area_table(points, force_dims)
    grid, encoded_grid = fill_shape(points)
    max_area = 0
    loop_count = 0 # temp
    for p1,p2 in itertools.combinations(points, 2):
        print(f"trying {p1=}, {p2=}")
        print_grid(grid, p1=p1, p2=p2)
        
        encoded_rect, rect_area = encode_rectangle(grid, p1,p2)
        
        shape_in_rect = rect_is_in_shape(encoded_rect, encoded_grid)
        if shape_in_rect:
            max_area = max(max_area, rect_area)
            # print(f"Rect in shape, rect area = {rect_area}")
        else:
            ...
            # print(f"Rect NOT in shape.")
        # print_grid(encoded_rect, width=len(grid[0]), p1=p1, p2=p2)
        
        
        if loop_count > 2:
            break
        loop_count += 1
    
    print(f"{loop_count=}")
    return max_area
            


def main() -> None:
    # test_points = load(TEST_FILE_NAME)
    # test_area = part1(test_points)
    # print(f"TEST data: Max area = {test_area}") # TEST data: Max area = 50
    # print()
    # 
    # test_area_p2 = part2(test_points)
    # print(f"TEST data Part 2: Max area = {test_area_p2}")
    # ###########

    prod_points = load(DATA_FILE_NAME)
    
    # prod_area = part1(prod_points)
    # print(f"PROD data: Max area = {prod_area}")  # PROD data: Max area = 4749838800
    # print()

    prod_area_p2 = part2(prod_points)
    print(f"PROD data Part 2: Max area = {prod_area_p2}")
    
    
    
if __name__ == '__main__':
    main()
    
"""
For test_file.txt, the filled shape is just the 8 points themselves, as it doesn't form a closed loop.
The largest rectangle is from (2,3) to (7,3), which contains 3 points. Area = 3.
Or (9,5) to (9,7), containing 2 points. Area = 2.
..............
.......#...#..
..............
..#....#......
..............
..#......#....
..............
.........#.#..
..............

actual filled shape:
..............
.......XXXXX..
.......XXXXX..
..XXXXXXXXXX..
..XXXXXXXXXX..
..XXXXXXXXXX..
.........XXX..
.........XXX..
..............

expected filled shape:
..............
.......#XXX#..
.......XXXXX..
..#XXXX#XXXX..
..XXXXXXXXXX..
..#XXXXXX#XX..
.........XXX..
.........#X#..
.............
"""
