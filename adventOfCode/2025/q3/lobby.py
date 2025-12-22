import os
from pathlib import Path

PATH = os.path.dirname(__file__)
DATA_FILE_NAME = "battery_banks.txt"
TEST_FILE_NAME = "test_file.txt"

def load_battery_banks() -> list[str]:
    banks: list[str] = []
    data_file_path = Path(PATH, DATA_FILE_NAME)
    print(f"{data_file_path=}")
    with open(data_file_path, mode='r', encoding="UTF-8") as input_file:
        for line in input_file:
            line = line.strip()
            banks.append(line.strip())
    return banks

def find_max_joltage(bank: str) -> int:
    first_index, second_index = 0, len(bank) -1
    max_joltage:int = 0
    # Find the first digit.
    first_int, second_int = 0,0
    for i in range(0, len(bank)-1 ):
        if int(bank[i]) > first_int:
            first_int = int(bank[i])
            first_index = i
    
    for i in range(len(bank)-1, first_index, -1 ):
        if int(bank[i]) > second_int:
            second_int = int(bank[i])
            second_index = i
    
    return int(bank[first_index] + bank[second_index])

def find_max_joltage_n(bank: str, n: int = 12) -> int:
    # joltage_indices will hold indexes into bank representing the digits that make the largest number
    joltage_indices: list[int]  = [] # will hold 12 elements
    """
    We need to pick 12 elements from bank such that their string digits combine to greate the largest number possible.
    Since we have to pick 12, the first element index cannot be greater than last bank index -12.
    After we pick the first element, the second element index cannot be greater than the last bank index -11
    ... etc.
    until we have picked all twelve
    """
    length = len(bank)
    left_index = 0
    num_to_pick = n
    while num_to_pick > 0:
        current_max_joltage = -1
        current_max_joltage_index = -1
        for i in range(left_index, length - num_to_pick + 1) :
            if int(bank[i]) > current_max_joltage:
                current_max_joltage = int(bank[i])
                current_max_joltage_index = i
        joltage_indices.append(current_max_joltage_index)
        left_index = current_max_joltage_index+ 1
        num_to_pick -=1


    if len(joltage_indices) > 12:
        raise IndexError(f"{len(joltage_indices)=}, expected len 12")
    
    return int("".join([ bank[i] for i in joltage_indices]))

# noinspection SpellCheckingInspection
def main() -> None:
    banks = load_battery_banks()
    print(f"{banks=}")
    line_joltages = list(map(lambda s: find_max_joltage(s), banks))
    print(f"{line_joltages=}")
    total_joltages = sum(line_joltages)
    print(f"{total_joltages=}")  # total_joltages=17435
    
    line_joltages_12 = list(map(lambda s: find_max_joltage_n(s,12), banks))
    print(f"{line_joltages_12=}")
    total_joltages_12 = sum(line_joltages_12)
    print(f"{total_joltages_12=}")
    """
    line_joltages_12=[987654321111, 811111111119, 434234234278, 888911112111]
                      987654321111  811111111119  434234234278  888911112111
    total_joltages_12=3121910778619
                      3121910778619
    """
    
if __name__ == '__main__':
    main()