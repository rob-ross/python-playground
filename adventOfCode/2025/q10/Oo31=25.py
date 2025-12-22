from collections import defaultdict


def parse_raw(raw: str):
    lines = raw.splitlines()
    out = list[tuple[list[bool], list[list[int]], list[int]]]()
    for line in lines:
        lights, *buttons, joltages = line.split()
        lights = list(lights[1:-1]).mapped(lambda c: c == "#")
        buttons = list(buttons).mapped(lambda b: extract_ints(b))
        joltages = extract_ints(joltages)
        out.append((lights, buttons, joltages))
    return out
def part_one(data=data):
    total = 0
    for lights, buttons, _ in data:
        if lights.none():
            continue
        for i in count(1):
            for my_buttons in buttons.combinations(i):
                test = list(False for _ in lights)
                for button in my_buttons:
                    for pos in button:
                        test[pos] = not test[pos]
                if test == lights:
                    total += i
                    break
            else:
                continue
            break
    return total
def part_two(data=data):
    total = 0
    for _, buttons, joltages in data:
        solver = z3.Optimize()
        variables = [z3.Int(f"x{i}") for i in range(len(buttons))]
        used = defaultdict(int)
        for var, button in zip(variables, buttons):
            solver.add(var >= 0)
            for pos in button:
                used[pos] = used[pos] + var
        for pos, count in enumerate(joltages):
            solver.add(used[pos] == count)
        solver.minimize(sum(variables))
        if solver.check() == z3.sat:
            model = solver.model()
            total += sum(model[var].as_long() for var in variables)
    return total