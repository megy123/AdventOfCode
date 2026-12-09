# AdventOfCode 2026 Day 9

# Read input data

from pathlib import Path

with open(Path(__file__).with_name("input")) as f:
    data = [list(row) for row in f.read().splitlines()]

# Part 1

options = {'-', '|', 'F', 'L', 'J', '7'}

flag = True
while flag:
    flag = False
    
    for y in range(len(data)):
        for x in range(len(data[y])):
            if data[y][x] != '.':
                continue
            
            allowed = []
            blocked = []
            
            if y == 0:
                blocked.append('U')
                if data[y + 1][x] in ['L', 'J', '|']:
                    allowed.append('D')
                elif data[y + 1][x] in ['#', '-', 'F', '7']:
                    blocked.append('D')
            elif y == len(data) - 1:
                blocked.append('D')
                if data[y - 1][x] in ['#', 'L', 'J', '-']:
                    blocked.append('U')
                elif data[y - 1][x] in ['|', 'F', '7']:
                    allowed.append('U')
            else:
                if data[y + 1][x] in ['L', 'J', '|']:
                    allowed.append('D')
                elif data[y + 1][x] in ['#', '-', 'F', '7']:
                    blocked.append('D')
                    
                if data[y - 1][x] in ['#', 'L', 'J', '-']:
                    blocked.append('U')
                elif data[y - 1][x] in ['|', 'F', '7']:
                    allowed.append('U')

            if x == 0:
                blocked.append('L')
                if data[y][x + 1] in ['7', 'J', '-']:
                    allowed.append('R')
                elif data[y][x + 1] in ['#', '|', 'F', 'L']:
                    blocked.append('R')
            elif x == len(data[0]) - 1:
                blocked.append('R')
                if data[y][x - 1] in ['#', '|', '7', 'J']:
                    blocked.append('L')
                elif data[y][x - 1] in ['-', 'F', 'L']:
                    allowed.append('L')
            else:
                if data[y][x - 1] in ['#', '|', '7', 'J']:
                    blocked.append('L')
                elif data[y][x - 1] in ['-', 'F', 'L']:
                    allowed.append('L')
                    
                if data[y][x + 1] in ['7', 'J', '-']:
                    allowed.append('R')
                elif data[y][x + 1] in ['#', '|', 'F', 'L']:
                    blocked.append('R')

            if len(blocked) == 2:
                cp = options.copy()
                if 'L' in blocked:
                    cp.difference_update('J7-')
                if 'R' in blocked:
                    cp.difference_update('FL-')
                if 'U' in blocked:
                    cp.difference_update('|LJ')
                if 'D' in blocked:
                    cp.difference_update('|F7')
                    
                if len(cp) != 1:
                    print("Len error:", x , y, cp)
                    exit(1)
                else:
                    data[y][x] = cp.pop()
                    flag = True
                    continue
            
            if len(allowed) == 2:
                cp = options.copy()
                if 'L' in allowed:
                    cp.difference_update('FL|')
                if 'R' in allowed:
                    cp.difference_update('J7|')
                if 'U' in allowed:
                    cp.difference_update('-F7')
                if 'D' in allowed:
                    cp.difference_update('-JL')
                    
                if len(cp) != 1:
                    print("Len error:", x , y, cp)
                    exit(1)
                else:
                    data[y][x] = cp.pop()
                    flag = True
                    continue


times = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}

result = 0

for y in range(len(data)):
    for x in range(len(data[y])):
        result += times.get(data[y][x], 0) * (1 + y + 1000 * x)

print(result)

# Part 2


