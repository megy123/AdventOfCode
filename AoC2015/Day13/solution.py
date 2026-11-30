# AdventOfCode 2015 Day 13

from itertools import permutations

# Read input data

data = []

with open("input") as f:
    data = f.readlines()
    
# Process data

processed_data = []
people = []

for line in data:
    temp = line.split(" ")
    if not temp[0] in people:
        people.append(temp[0])
        
    if line.count("lose") > 0:
        processed_data.append((int(temp[3]) * (-1), (temp[0], temp[10].strip()[:-1])))
    else:
        processed_data.append((int(temp[3]), (temp[0], temp[10].strip()[:-1])))

def best_happiness(people, happiness):
    best_score = None

    for remaining in permutations(people[1:]):
        seating = (people[0], *remaining)
        score = 0

        for i, person in enumerate(seating):
            neighbor = seating[(i + 1) % len(seating)]
            score += happiness[(person, neighbor)] + happiness[(neighbor, person)]

        if best_score is None or score > best_score:
            best_score = score

    return best_score


# Part 1

happiness = {pair: value for value, pair in processed_data}
print(best_happiness(people, happiness))

# Part 2

for person in people:
    happiness[("Me", person)] = 0
    happiness[(person, "Me")] = 0

print(best_happiness(people + ["Me"], happiness))
