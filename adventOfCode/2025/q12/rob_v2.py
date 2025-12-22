from math import prod

import os

from pathlib import Path

SHAPE_AREA: int = 9

with open(Path(os.path.dirname(__file__), "data.txt")) as input:
    valid_region_count: int = 0
    for line in input.read().split("\n\n")[-1].split("\n"):
        ra, rsc = [ls.strip() for ls in line.split(": ")]
        region_area =  prod(int(i) for i in ra.split(("x")))
        shapes_area = sum(int(i) * SHAPE_AREA for i in rsc.split())
        valid_region_count += shapes_area <= region_area

print(f"{valid_region_count=}")


# super dense version:
# with open(Path(os.path.dirname(__file__), "data.txt")) as input:
#     valid_region_count: int = 0
#     for line in input.read().split("\n\n")[-1].split("\n"):
#         valid_region_count +=  (lambda j: j[1] <= j[0]) ((lambda p: (prod(map(int, p[0].split('x'))), sum(int(n) * SHAPE_AREA for n in p[1].split())))( line.strip().split(': ')))
# 
# print(f"{valid_region_count=}")        