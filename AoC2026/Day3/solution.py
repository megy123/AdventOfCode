# AdventOfCode 2026 Day 3

# Read input data

with open("input") as f:
    data = f.read().splitlines()

# Process input

trees = set()

for y, row in enumerate(data):
    for x, tile in enumerate(row):
        if tile == "#":
            trees.add((x, y))

# Part 1

result = 0

for x, y in trees:
    max_side = min(len(data[y]) - x, len(data) - y)

    for side in range(1, max_side):
        if (x + side, y) in trees and (x, y + side) in trees and (x + side, y + side) in trees:
            result += 1

print(result)

# Part 2

result = 0

for x1, y1 in trees:
    for x2, y2 in trees:
        if (x1, y1) == (x2, y2):
            continue

        dx = x2 - x1
        dy = y2 - y1
        corner1 = (x1 - dy, y1 + dx)
        corner2 = (x2 - dy, y2 + dx)

        if corner1 in trees and corner2 in trees:
            result += 1

print(result // 4)
