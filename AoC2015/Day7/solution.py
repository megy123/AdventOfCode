# AdventOfCode 2015 Day 7

# Read input data

with open("input") as f:
    data = f.read().splitlines()

# Process input

processed_input = []

for line in data:
    expression, wire = line.split(" -> ")
    parts = expression.split()

    if len(parts) == 1:
        operation = "ASSIGN"
        operands = parts
    elif len(parts) == 2:
        operation, operand = parts
        operands = [operand]
    else:
        left, operation, right = parts
        operands = [left, right]

    processed_input.append((operation, operands, wire))


def get_signal(instructions, variables):
    while "a" not in variables:
        resolved = len(variables)

        for operation, operands, wire in instructions:
            if wire in variables:
                continue

            values = []

            for operand in operands:
                if operand.isdigit():
                    values.append(int(operand))
                elif operand in variables:
                    values.append(variables[operand])
                else:
                    break

            if len(values) != len(operands):
                continue

            if operation == "AND":
                result = values[0] & values[1]
            elif operation == "OR":
                result = values[0] | values[1]
            elif operation == "NOT":
                result = ~values[0]
            elif operation == "LSHIFT":
                result = values[0] << values[1]
            elif operation == "RSHIFT":
                result = values[0] >> values[1]
            else:
                result = values[0]

            variables[wire] = result & 0xFFFF

        if len(variables) == resolved:
            raise ValueError("Could not resolve wire a")

    return variables["a"]


# Part 1

result = get_signal(processed_input, {})
print(result)

# Part 2

result = get_signal(processed_input, {"b": result})
print(result)
