#!/bin/python3

# 2026.12.10, by @zachleach

with open("7.input") as f:
    lines = f.read().splitlines()

from collections import defaultdict

from_instructions = defaultdict(list)
between_instructions = defaultdict(list)

locations = {}

for line in lines:
    match line.split(" "):
        case [x, "is", "at", y]:
            locations[x] = y
        case [x, "is", "between", y, "and", z]:
            between_instructions[x] += [[y, z]]
        case [x, "is", y, "from", z]:
            from_instructions[x] += [[y, z]]


def compute_from(distance, loc):
    dx, dy = distance.split(",")
    lx, ly = loc.split(",")
    x = int(dx) + int(lx)
    y = int(dy) + int(ly)

    return f'{x},{y}'

def compute_between(loc_a, loc_b):
    ax, ay = locations[loc_a].split(",")
    bx, by = locations[loc_b].split(",")
    x = (int(ax) + int(bx)) // 2
    y = (int(ay) + int(by)) // 2

    return f'{x},{y}'

    
before = 0
while before != len(locations.keys()):
    before = len(locations.keys())

    to_remove_from = set()
    for k, v in from_instructions.items():
        for instruction in v:
            distance, loc_name = instruction
            if loc_name in locations:
                k_loc = compute_from(distance, locations[loc_name])
                locations[k] = k_loc
                to_remove_from.add(k)

    to_remove_between = set()
    for k, v in between_instructions.items():
        for instruction in v:
            loc_a, loc_b = instruction
            if loc_a in locations and loc_b in locations:
                k_loc = compute_between(loc_a, loc_b)
                locations[k] = k_loc
                to_remove_between.add(k)

    for k in to_remove_from:
        from_instructions.pop(k)
    for k in to_remove_between:
        between_instructions.pop(k)

print(locations['SHOVEL'])

