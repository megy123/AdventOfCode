# AdventOfCode 2026 Day 5

# Read input data

from itertools import product

with open("input") as f:
    data = f.read().replace("[", "").replace("]", "").split()

# Part 1

def get_perm(used_ops, pattern_len):
    permutations = []
    for ops in product(sorted(used_ops), repeat=pattern_len):
        permutations.append(list(ops))
    return permutations

def do_operation(num, op):
    if op.find("*") != -1:
        return num * int(op.replace("*", ""))
    elif op.find("/") != -1:
        return num // int(op.replace("/", ""))
    elif op.find("->") != -1:
        tmp = op.split("->")
        return int(str(num).replace(tmp[0], tmp[1]))
    elif op == "bksp":
        return num // 10
    elif op == "oct":
        return int(oct(num)[2:])
    else:
        return num * 10 + int(op)

results = {0}

for press_count in range(1, 4):
    for perm in get_perm(data, press_count):
        part_result = 0
        for op in perm:
            part_result = do_operation(part_result, op)
        results.add(part_result)

print(sum(results))

# Part 2


