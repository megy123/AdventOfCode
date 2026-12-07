# AdventOfCode 2026 Day 7

# Read input data

from fractions import Fraction

with open("input") as f:
    data = f.read().splitlines()

# Process data

processed_data = {}
rules = []

for value in data:
    temp = value.split(" ")
    if value.find("between") != -1:
        rule = ['B', temp[3], temp[5]]
    elif value.find("from") != -1:
        tmp_cords = temp[2].split(",")
        rule = ['F', [int(tmp_cords[0]), int(tmp_cords[1])], temp[4]]
    else:
        tmp_cords = temp[3].split(",")
        rule = ['A', [int(tmp_cords[0]), int(tmp_cords[1])]]

    processed_data[temp[0]] = rule
    rules.append((temp[0], rule))

# Part 1

def solve_rec(op):
    unwrapped_op = processed_data[op]
    
    if unwrapped_op[0] == "A":
        return unwrapped_op[1]
    elif unwrapped_op[0] == "B":
        val1 = solve_rec(unwrapped_op[1])
        val2 = solve_rec(unwrapped_op[2])
        return [(val1[0] + val2[0]) // 2,
                (val1[1] + val2[1]) // 2]
    else:
        val1 = unwrapped_op[1]
        val2 = solve_rec(unwrapped_op[2])
        return [val1[0] + val2[0], val1[1] + val2[1]]
    

x, y = solve_rec("SHOVEL")
print(f"{x},{y}")

# Part 2

def solve_part2(op):
    unwrapped_op = processed_data[op]
    
    if unwrapped_op[0] == "A":
        return unwrapped_op[1]
    elif unwrapped_op[0] == "B":
        val1 = solve_rec(unwrapped_op[1])
        val2 = solve_rec(unwrapped_op[2])
        return [(val1[0] + val2[0]) // 2,
                (val1[1] + val2[1]) // 2]
    else:
        val1 = unwrapped_op[1]
        val2 = solve_rec(unwrapped_op[2])
        return [val1[0] + val2[0], val1[1] + val2[1]]

x, y = solve_part2("X")
print(f"{x},{y}")
