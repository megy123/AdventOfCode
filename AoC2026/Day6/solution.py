# AdventOfCode 2026 Day 6

# Read input data

from collections import deque
from math import isqrt

with open("input") as f:
    data = f.read().splitlines()

# Process data

processed_data = {}

for value in data:
    left, right = value.split("-")

    for light in right.split(","):
        processed_data.setdefault(left, set()).add(light)
        processed_data.setdefault(light, set()).add(left)


# Part 1

def get_distances(start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        light = queue.popleft()
        for neighbor in processed_data[light]:
            if neighbor not in distances:
                distances[neighbor] = distances[light] + 1
                queue.append(neighbor)

    return distances

grid_size = isqrt(len(processed_data))
corner_distances = {}

for light in processed_data:
    if len(processed_data[light]) == 2:
        corner_distances[light] = get_distances(light)

for light in processed_data:
    if all(distances[light] == grid_size - 1 for distances in corner_distances.values()):
        print(light)
        break

# Part 2

def get_coordinates(known_positions, target):
    side = grid_size - 1
    origin = next(iter(corner_distances))
    origin_distances = corner_distances[origin]
    x_corner = next(corner for corner in corner_distances if origin_distances[corner] == side)
    x_distances = corner_distances[x_corner]

    positions = {}

    for light in [*known_positions, target]:
        # The distances from the two corners are x + y and side - x + y.
        x = (origin_distances[light] - x_distances[light] + side) // 2
        y = origin_distances[light] - x
        positions[light] = x, y

    anchor_x, anchor_y = known_positions["1"]

    for x_axis, y_axis in [(0, 1), (1, 0)]:
        for x_sign in [1, -1]:
            for y_sign in [1, -1]:
                offset_x = anchor_x - x_sign * positions["1"][x_axis]
                offset_y = anchor_y - y_sign * positions["1"][y_axis]

                for light, (x, y) in known_positions.items():
                    light_x = offset_x + x_sign * positions[light][x_axis]
                    light_y = offset_y + y_sign * positions[light][y_axis]
                    if (light_x, light_y) != (x, y):
                        break
                else:
                    target_x = offset_x + x_sign * positions[target][x_axis]
                    target_y = offset_y + y_sign * positions[target][y_axis]
                    return target_x, target_y

known_positions = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
x, y = get_coordinates(known_positions, "2026")
print(f"{x},{y}")
