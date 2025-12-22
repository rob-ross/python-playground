from collections import Counter

import os
from copy import copy
from pathlib import Path

PATH = os.path.dirname(__file__)
DATA_FILE_NAME = "data.txt"
TEST_FILE_NAME = "test_file.txt"

data_file_path = Path(PATH, TEST_FILE_NAME)
print(f"{data_file_path=}")

with open(data_file_path, mode='r', encoding="UTF-8") as input_file:
    RAW = input_file.read()

START = RAW.index("S")
SPLITTERS = [i for row in RAW.splitlines() for i, char in enumerate(row) if char == "^"]
print(f"{START=}, {SPLITTERS=}")

def part_one():
    nsplits, beams = 0, {START}
    for splitter in SPLITTERS:
        if splitter in beams:
            nsplits += 1
            beams.remove(splitter)
            beams.update((splitter - 1, splitter + 1))
    return nsplits

def part_two():
    beams = Counter({START: 1})
    for splitter in SPLITTERS:
        if splitter in beams:
            count = beams.pop(splitter)
            beams[splitter - 1] += count
            beams[splitter + 1] += count
    return beams.total()

if __name__ == '__main__':
    total = part_two()
    print(f"{total=}")