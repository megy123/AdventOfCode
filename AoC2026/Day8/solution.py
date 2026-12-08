# AdventOfCode 2026 Day 8

# Read input data


with open("input") as f:
    data = f.read().splitlines()

# Process data

seed = data[0].split(" ")[1]
start = int(data[1].split(" ")[2])
length = int(data[2].split(" ")[2])

#print(f"Seed: {seed}, Start: {start}, Length: {length}")

# Part 1

def calculate_password(seed, start, length):
    constructed = seed
    from_take = 0
    take = 1
    while len(constructed) < start + length:
        constructed = constructed + constructed[from_take:from_take+take][::-1]
        from_take += 1
        take += 1
    return constructed[start-1:start+length-1]
    
print(calculate_password(seed, start, length))

# Part 2

def better_calculate_password(seed, start, length):
    if len(seed) == 1:
        return seed * length

    password = ""

    for position in range(start - 1, start + length - 1):
        while position >= len(seed):
            first = 1
            last = position + 1

            # find the step that added this position
            while first < last:
                take = (first + last) // 2
                block_end = len(seed) + take * (take + 1) // 2
                if position < block_end:
                    last = take
                else:
                    first = take + 1

            take = first
            block_start = len(seed) + take * (take - 1) // 2
            offset = position - block_start

           
            from_take = take - 1
            position = from_take + take - 1 - offset

        password += seed[position]

    return password

print(better_calculate_password(seed, start + 100000000000000, length))
