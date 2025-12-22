from numbers import Number

from copy import copy

import math

from itertools import combinations

from pathlib import Path
import os

PATH = os.path.dirname(__file__)
DATA_FILE_NAME = "data.txt"
TEST_FILE_NAME = "test_file.txt"
INF = 10**18


def load(file_name) -> list[ tuple[str, list[tuple[int, ...]], list[int] ] ]:
    """
    example line: [.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}
    first section between [] shows how many total lights on the console and the # symbols indicate the desired final 
    state after applying the buttons. # means light is on
     the last section is wiring_str diagram, between curly braces {}
    middle section are the buttons "()"  and which lights they toggle on/off.
    
    """
    data_file_path = Path(PATH, file_name)
    print(f"{data_file_path=}")
    
    data = []
    with open(data_file_path, mode='r', encoding="UTF-8") as input_file:
        for line in input_file:
            line = line.strip()
            last_light_index = line.index("]")
            wiring_start = line.index("{")
            
            light_str = line[1:last_light_index].strip()
            
            button_str = line[last_light_index + 1: wiring_start].strip()
            #  buttons: has the form of "(3) (1,3) (2) (2,3) (0,2) (0,1)"
            #print(f"{button_str=}")
            buttons: list[tuple[int, ...]] =  []
            for indices_str in [ o[1:-1] for o in button_str.split()]:
                buttons.append( tuple(map(int,indices_str.split(","))))
            #print(f"  {buttons=}")       
                    
            wiring_str = line[wiring_start:].strip()
            joltages = list(map(int, wiring_str[1:-1].split(",")))
            #print(f"{joltages=}")
            data.append( (light_str, buttons, joltages) )
    
    
    return data

def part1(file_name) -> None:
    data = load(file_name)
    print(data)
    
    total_button_presses = 0
    for lights, buttons, _ in data:
        num_lights = len(lights)
        target = 0
        # The lights string is read from left-to-right, but bit indices are
        # typically right-to-left. We need to adjust the index.
        # For '[.##.]', we want target 0b0110.
        for i, light_state in enumerate(lights):
            if light_state == '#':
                target = target | (1 << (num_lights - 1 - i))
        
        #print(f"Lights: {lights}, Buttons: {buttons}, Target: {target:0{num_lights}b}")
        button_toggles = calc_button_light_states(num_lights, buttons)
        
        solution = find_shortest_combination(button_toggles, target)
        # The print statements below are sufficient for showing the solution.
        # The logic for on_light_buttons_map has been superseded by the more robust find_shortest_combination.
        
        if solution:
            # print(f"Solution found for {lights} with {len(solution)} button presses:")
            total_button_presses += len(solution)
            # for s in solution:
            #     print(f"  - Button with mask {s:0{num_lights}b}, {button_light_indices[button_toggles.index(s)]}")
        else:
            ...
            # print("No solution found.")
    
    print(f"\nfewest button presses required: {total_button_presses}")

def calc_button_light_states(num_lights:int, buttons: list[tuple[int, ...]]):
    """
    
    :param buttons: in the form of "[(3), (1,3), (2), (2,3), (0,2), (0,1)]" 
    :return: 
    """
    
    #print(f"{light_indices=}")
    button_toggles: list [int] = []
    for indices in buttons:
        state = 0
        for i in indices:
            state = state | (1 << ( num_lights - 1 - i))
        button_toggles.append(state)
    
    #print([ f"{b:0{num_lights}b}" for b in button_toggles])
    
    return button_toggles

def find_shortest_combination(button_toggles: list[int], target: int) -> list[int] | None:
    """
    Finds the smallest subset of button_toggles that XORs to the target.

    :param button_toggles: A list of integers representing the bitmasks for each button.
    :param target: The target integer bitmask to achieve.
    :return: The smallest list of button toggles that form the solution, or None if no solution is found.
    """
    num_buttons = len(button_toggles)
    
    # Iterate through all possible combination sizes, from 1 to num_buttons
    for r in range(1, num_buttons + 1):
        # Try all combinations of size 'r'
        for combo in combinations(button_toggles, r):
            current_state = 0
            for button_mask in combo:
                current_state ^= button_mask
            
            if current_state == target:
                return list(combo)  # Found the shortest combination
    return None # No solution found



# PART 2
# bifurcation algorithm from tenthmascot on Reddit
# https://www.reddit.com/r/adventofcode/comments/1pk87hl/2025_day_10_part_2_bifurcate_your_way_to_victory/
def subtract_from_joltages(joltages: list[int], combo: tuple[tuple[int, ...], ...]):
    result: list[int] = copy(joltages)
    for b in combo:
        for i in b:
            result[i] -= 1
    result = [ j // 2 for j in result]
    if any(j < 0 for j in result):
        return None
    return result

BIG_INT = 2^16

def part2(file_name) -> None:
    data = load(file_name)
    print(data)
    
    def fewest_button_presses(joltages: list[int]) -> int:
        """Return the lowest number of button presses to reach these joltages
        """
        if all(j == 0 for j in joltages):
            # base case
            return 0
        
        if any(j < 0 for j in joltages):
            # no solution
            return BIG_INT
                
        target = calc_target_state_from_joltages(joltages)
        valid_combinations = find_all_valid_button_combinations(buttons, button_toggles, target)
        if not valid_combinations:
            print(f"NO VALID COMBOS")
            return BIG_INT
        
        all_combo_presses: list[int] = []
        for combo in valid_combinations:
            next_joltages = subtract_from_joltages(joltages, combo)
            if next_joltages is None:
                continue
            combo_presses = 2 * fewest_button_presses(next_joltages) + len(combo)
            print(f"  {combo=}, {next_joltages=}, {combo_presses=}")
            all_combo_presses.append(combo_presses)
        
        print(f"{all_combo_presses=}")    
        return min(all_combo_presses)
    
    for lights, buttons, joltages in data:
        
        # target = calc_target_state_from_joltages(joltages)
        # print_target_state(target, num_lights)
        # button_lookup: dict[tuple[int,...], int] = {b : i for i, b in enumerate(buttons)}
    
        button_toggles = calc_button_light_states(len(lights), buttons)                
        #valid_combinations = find_all_valid_button_combinations(buttons, button_toggles, target)
        print()
        fewest_presses = fewest_button_presses(joltages)
        print(f"Fewest presses for {joltages}, {buttons} = {fewest_presses}")



        
def calc_target_state_from_joltages(joltages: list[int]) -> int:
    """Return the target state for the joltages as an int bitmask"""
    target = 0
    num_joltages = len(joltages)
    #print(f"  {joltages=}")
    for i, joltage in enumerate(joltages):
        if joltage & 1:
            # joltage is odd, set that bit
            # The joltage values are read from left-to-right, but bit indices are
            # typically right-to-left. We need to adjust the index.
            # For [3, 5, 4, 7 ], we want target 0b1101 (odd values set the bit)
            target = target | (1 << (num_joltages - 1 - i))
    return target

def print_target_state(target: int, num_bits:int) -> None:
    display_str = []
    for i in range(num_bits):
        bitmask = 1 << (num_bits - 1 - i)
        if bitmask & target:
            display_str.append("#")
        else:
            display_str.append(".")
    print(f'{"".join(display_str)}, {target:0b} ')
            

def find_all_valid_button_combinations(buttons: list[tuple[int,...]], button_toggles: list[int], target: int) -> list[tuple[tuple[int, ...],...]] :
    """Find all the button combinations that will match the light console state in target"""
    num_buttons = len(buttons)
    valid_combinations: list[tuple[tuple[int, ...],...]] = []
    # we need to be able to find the button's index by its value. 
    button_lookup: dict[tuple[int,...], int] = {b : i for i, b in enumerate(buttons)}
    #print(f"{button_lookup=}")
    # Iterate through all possible combination sizes, from 1 to num_buttons
    for r in range(1, num_buttons + 1):
        # Try all combinations of size 'r'
        for combo in combinations(buttons, r):
            current_state = 0
            for button in combo:
                button_mask = button_toggles[button_lookup[button]]
                current_state ^= button_mask
            
            if current_state == target:
                valid_combinations.append(combo)
    return valid_combinations 
    
    
def all_joltages_are_even(joltages: list[int]) -> bool:
    """
    Checks if all joltages in the list are even.
    This is an example of using the all() function which short-circuits.
    It returns True if the predicate is True for all elements, otherwise False.
    """
    return all(joltage % 2 == 0 for joltage in joltages)
    
    
def main() -> None:
    # print("part1 TEST:")
    # part1(TEST_FILE_NAME)  # the correct answer is 7
    # print("\npart1 PROD:")
    # part1(DATA_FILE_NAME)  # the correct answer is 455
    
    # PART 2
    
    print("\npart2 TEST:")
    part2(TEST_FILE_NAME)  # the correct answer is 7
    print("\npart2 PROD:")
    #part2(DATA_FILE_NAME)  # the correct answer is 455

if __name__ == '__main__':
    main()        