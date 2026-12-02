# AdventOfCode 2026 Day 2

# Read input data

data = []

with open("input") as f:
    data = f.read().strip()

# Part 1
current = 'r'
result = 0
#roygbv

def calc_distance(a, b) -> int:
    translation_rable = {
        'r': {
            'r': 6,
            'o': 1,
            'y': 2,
            'g': 3,
            'b': 4,
            'v': 5
        },
        'o': {
            'r': 5,
            'o': 6,
            'y': 1,
            'g': 2,
            'b': 3,
            'v': 4
        },
        'y': {
            'r': 4,
            'o': 5,
            'y': 6,
            'g': 1,
            'b': 2,
            'v': 3
        },
        'g': {
            'r': 3,
            'o': 4,
            'y': 5,
            'g': 6,
            'b': 1,
            'v': 2
        },
        'b': {
            'r': 2,
            'o': 3,
            'y': 4,
            'g': 5,
            'b': 6,
            'v': 1
        },
        'v': {
            'r': 1,
            'o': 2,
            'y': 3,
            'g': 4,
            'b': 5,
            'v': 6
        },
    }
    return translation_rable[a][b]

for c in data:
    result += calc_distance(current, c)
    current = c
    
print(result)

# Part 2

waypoint_cnt = []
colors = ['r', 'o', 'y', 'g', 'b', 'v']

for c in colors:
    waypoint_cnt.append(data.count(c))
    
#print(waypoint_cnt)

result = 0

for num in waypoint_cnt:
    result += num * 6 - 1
    
result += 1

print(result)
