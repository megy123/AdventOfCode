# AdventOfCode 2026 Day 10

# Read input data

from collections import deque
from heapq import heappop, heappush
from itertools import combinations, product

with open("input") as f:
    data = f.read().strip().split("\n\n")

# Part 1

def get_distance(region, x, y):
    queue = deque([(x, y, 0)])
    visited = {(x, y)}

    while queue:
        x, y, distance = queue.popleft()
        if region[y][x] == "S":
            return distance

        for nx, ny in [(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)]:
            if 0 <= ny < len(region) and 0 <= nx < len(region[ny]):
                if region[ny][nx] != "#" and (nx, ny) not in visited:
                    visited.add((nx, ny))
                    queue.append((nx, ny, distance + 1))

    raise ValueError("The robot cannot reach a shelter")

result = 1

for value in data:
    region = value.splitlines()
    region_result = 0

    for y in range(len(region)):
        for x in range(len(region[y])):
            if region[y][x] == "@":
                region_result += get_distance(region, x, y)

    result *= region_result

print(result)

# Part 2


