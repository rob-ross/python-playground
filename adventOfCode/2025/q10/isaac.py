import math

import collections

import itertools


def solve_one_line(buttons, jolts) -> int:
    # Find all the results (with min steps) of hitting any button combination.
    button_combos = {}
    for steps in range(0, len(buttons) + 1):
        for combo in itertools.combinations(buttons, steps):
            count = collections.Counter(itertools.chain.from_iterable(combo))
            counts = tuple(count.get(i, 0) for i in range(len(jolts)))
            button_combos.setdefault(counts, steps)
    
    def recursive_solve_bit(jolts):
        """Recursively solve rightmost bit."""
        if all(i == 0 for i in jolts):
            return 0
        best = math.inf
        for pattern, steps in button_combos.items():
            remaining = [jolt - pushed for jolt, pushed in zip(jolts, pattern)]
            if any(i % 2 == 1 or i < 0 for i in remaining):
                continue
            total_steps = steps + 2 * recursive_solve_bit([i >> 1 for i in remaining])
            best = min(best, total_steps)
        return best
    
    return recursive_solve_bit(jolts)


def part2(puzzle_input) -> int:
    return sum(solve_one_line(buttons, jolts) for *_, buttons, jolts in puzzle_input)