# AdventOfCode 2026 Day 1

# Read input data

data = []

with open("input") as f:
    for line in f:
        if line.strip():
            data.append(int(line))

# Process input

counts = {}

for container_id in data:
    counts[container_id] = counts.get(container_id, 0) + 1

# Part 1

common = []
result = 1

for _ in range(3):
    best_id = None

    for container_id, count in counts.items():
        if container_id in common:
            continue
        if best_id is None or count > counts[best_id]:
            best_id = container_id

    if best_id is None:
        break
    common.append(best_id)
    result *= best_id

print("Part 1 result:", result)

# Part 2

rare = []
result = 1

for _ in range(3):
    best_id = None

    for container_id, count in counts.items():
        if container_id in rare:
            continue
        if best_id is None or count < counts[best_id]:
            best_id = container_id

    if best_id is None:
        break
    rare.append(best_id)
    result *= best_id

print("Part 2 result:", result)
