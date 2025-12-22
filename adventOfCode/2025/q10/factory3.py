from __future__ import annotations

from itertools import combinations
from pathlib import Path
from typing import Iterable
import os


# Implement Part 2 in this file only (per instructions)

PATH = os.path.dirname(__file__)
DATA_FILE_NAME = "data.txt"
TEST_FILE_NAME = "test_file.txt"
BIG_INT = 10 ** 9


def load(file_name: str) -> list[tuple[str, list[tuple[int, ...]], list[int]]]:
    """
    Parse input lines of the form:
      [.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}

    Returns list of tuples: (lights_str, buttons, joltages)
      - lights_str: raw string inside [] (e.g., .##.)
      - buttons: list of tuples of indices per ()
      - joltages: list of ints inside {}
    """
    data_file_path = Path(PATH, file_name)
    data: list[tuple[str, list[tuple[int, ...]], list[int]]] = []
    with open(data_file_path, mode="r", encoding="utf-8") as f:
        for raw in f:
            line = raw.strip()
            if not line:
                continue
            last_light_index = line.index("]")
            wiring_start = line.index("{")

            light_str = line[1:last_light_index].strip()

            button_str = line[last_light_index + 1 : wiring_start].strip()
            buttons: list[tuple[int, ...]] = []
            if button_str:
                # tokens are like: (3) (1,3) (2)
                for token in button_str.split():
                    inner = token[1:-1]
                    if inner == "":
                        buttons.append(())
                    else:
                        buttons.append(tuple(map(int, inner.split(","))))

            wiring_str = line[wiring_start:].strip()
            joltages = list(map(int, wiring_str[1:-1].split(",")))

            data.append((light_str, buttons, joltages))
    return data


def calc_button_light_states(num_lights: int, buttons: list[tuple[int, ...]]) -> list[int]:
    """Convert per-button index tuples into bitmasks aligned to lights order.

    Bit 0 corresponds to the rightmost light; leftmost light is the highest bit.
    """
    toggles: list[int] = []
    for indices in buttons:
        state = 0
        for i in indices:
            state |= 1 << (num_lights - 1 - i)
        toggles.append(state)
    return toggles


def calc_target_state_from_joltages(joltages: list[int]) -> int:
    """Build target bitmask: bit set where corresponding joltage is odd."""
    target = 0
    n = len(joltages)
    for i, j in enumerate(joltages):
        if j & 1:
            target |= 1 << (n - 1 - i)
    return target


def find_all_valid_button_combinations(
    buttons: list[tuple[int, ...]], button_toggles: list[int], target: int
) -> list[tuple[tuple[int, ...], ...]]:
    """
    Using Part 1 parity logic: find all subsets of buttons whose XOR of bitmasks
    equals target.
    Returns the button index-tuples combo (not masks) to facilitate later joltage
    subtraction.
    """
    num_buttons = len(buttons)
    valid: list[tuple[tuple[int, ...], ...]] = []
    lookup: dict[tuple[int, ...], int] = {b: i for i, b in enumerate(buttons)}
    # Important edge case: if target parity is 0, pressing no buttons this round
    # is a valid pattern. This allows us to just halve the joltages and recurse.
    if target == 0:
        valid.append(tuple())
    for r in range(1, num_buttons + 1):
        for combo in combinations(buttons, r):
            state = 0
            for b in combo:
                state ^= button_toggles[lookup[b]]
            if state == target:
                valid.append(combo)
    return valid


def subtract_from_joltages(
    joltages: list[int], combo: Iterable[tuple[int, ...]]
) -> list[int] | None:
    """Apply one round of the selected combo (each button pressed once), then halve.

    For each button in combo: decrement the corresponding counters by 1.
    Then divide all counters by 2 (integer division).
    If any counter becomes negative, return None to indicate invalid path.
    """
    result = joltages[:]
    for b in combo:
        for idx in b:
            result[idx] -= 1
    if any(v < 0 for v in result):
        return None
    return [v // 2 for v in result]


def fewest_button_presses_for_machine(
    buttons: list[tuple[int, ...]], joltages: list[int]
) -> int:
    """Bifurcation recursion with memoization per machine."""

    num_lights = len(joltages)
    button_toggles = calc_button_light_states(num_lights, buttons)
    memo: dict[tuple[int, ...], int] = {}

    def dfs(state: tuple[int, ...]) -> int:
        if state in memo:
            return memo[state]
        if all(v == 0 for v in state):
            memo[state] = 0
            return 0
        if any(v < 0 for v in state):
            return BIG_INT

        target = calc_target_state_from_joltages(list(state))
        valid_combos = find_all_valid_button_combinations(buttons, button_toggles, target)
        if not valid_combos:
            memo[state] = BIG_INT
            return BIG_INT

        best = BIG_INT
        for combo in valid_combos:
            next_state_list = subtract_from_joltages(list(state), combo)
            if next_state_list is None:
                continue
            sub = dfs(tuple(next_state_list))
            if sub >= BIG_INT:
                continue
            presses = 2 * sub + len(combo)
            if presses < best:
                best = presses
        memo[state] = best
        return best

    return dfs(tuple(joltages))


def part2(file_name: str) -> None:
    data = load(file_name)
    total = 0
    for _lights, buttons, joltages in data:
        presses = fewest_button_presses_for_machine(buttons, joltages)
        print(f"Fewest presses for {joltages} = {presses}")
        total += presses
    print(f"\nFewest total button presses required: {total}")


def main() -> None:
    # Test
    print("part2 TEST:")
    part2(TEST_FILE_NAME)
    # Prod
    print("\npart2 PROD:")
    part2(DATA_FILE_NAME)


if __name__ == "__main__":
    main()
