
import math
import os
from pathlib import Path

PATH = os.path.dirname(__file__)
DATA_FILE_NAME = "data.txt"
TEST_FILE_NAME = "test_file.txt"

def load(file_name: str):
    
    data_file_path = Path(PATH, file_name)
    print(f"{data_file_path=}")
    
    points: list[tuple[int,int,int]] = []
    with open(data_file_path, mode='r', encoding="UTF-8") as input_file:
        for line in input_file:
            line = line.strip()
            x_str, y_str, z_str = line.split(',')
            point = (int(x_str), int(y_str), int(z_str))
            points.append(point)
    
    return points


def parse_raw(raw: str):
    return extract_ints(raw).chunked(3)

Loc = tuple[int, int, int]

def sqr_dist(a: tuple[int, int, int], b: tuple[int, int, int]) -> float:
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2

def part_one(data, count: int = 1000):
    circuits: dict[Loc, set[Loc]] = (
        data.mapped(lambda loc: (loc, {loc})).iter().collect(dict)
    )
    j = 0
    for a, b in data.combinations(2).sorted(lambda locs: sqr_dist(*locs)):
        j += 1
        if j > count:
            break
        for i in circuits[a] | circuits[b]:
            circuits[i] |= circuits[a] | circuits[b]
    largest = []
    for i in sorted(circuits.values(), key=len, reverse=True):
        if i not in largest:
            largest.append(i)
            if len(largest) == 3:
                return math.prod(len(i) for i in largest)

def part_two(data):
    circuits: dict[Loc, set[Loc]] = (
        data.mapped(lambda loc: (loc, {loc})).iter().collect(dict)
    )
    for a, b in data.combinations(2).sorted(lambda locs: sqr_dist(*locs)):
        if a in circuits[b]:
            continue
        for i in circuits[a] | circuits[b]:
            circuits[i] |= circuits[a] | circuits[b]
        if len(circuits[a]) == len(data):
            return a[0] * b[0]
        
        
def main():
    data = load(TEST_FILE_NAME)
    part_one(data, 10)
 
if __name__ == '__main__':
    main()    