# AdventOfCode 2026 Day 4

# Read input data

from itertools import product


with open("input") as f:
    data = f.read().splitlines()

# Part 1

def check_pattern(pattern, barcode):
    for index, letter in enumerate(barcode):
        pattern_index = index % len(pattern)
        if pattern[pattern_index] != letter and letter != '?':
            return False
    return True

def get_perm(used_colors, pattern_len):
    return ["".join(colors) for colors in product(sorted(used_colors), repeat=pattern_len)]

result = 0

for barcode in data:
    used_colors = {c for c in barcode if c != "?"}
    if len(used_colors) <= 1:
        result += 1
        continue

    for pattern_len in range(len(used_colors), len(barcode)):
        perms = get_perm(used_colors, pattern_len)
        if any(check_pattern(pattern, barcode) for pattern in perms):
            result += pattern_len
            break
    else:
        result += len(barcode)


print(result)

# Part 2

def shortest_pattern_length(barcode):
    known_colors = [(index, color) for index, color in enumerate(barcode) if color != "?"]

    for pattern_len in range(1, len(barcode)):
        slots = {}
        for index, color in known_colors:
            slot = index % pattern_len
            if slot in slots and slots[slot] != color:
                break
            slots[slot] = color
        else:
            return pattern_len

    return len(barcode)


print(shortest_pattern_length("".join(data)))
