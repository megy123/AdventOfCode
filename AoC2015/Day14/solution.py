# AdventOfCode 2015 Day 14

# Read input data

data = []

with open("input") as f:
    data = f.readlines()
    
# Process data

processed_data = []

for line in data:
    temp = line.split(" ")
    processed_data.append((int(temp[3]), int(temp[6]), int(temp[-2])))


def distance_at(reindeer, seconds):
    speed, fly_time, rest_time = reindeer
    cycles, remaining = divmod(seconds, fly_time + rest_time)
    return (cycles * fly_time + min(remaining, fly_time)) * speed


race_duration = 2503

# Part 1

print(max(distance_at(reindeer, race_duration) for reindeer in processed_data))

# Part 2

def race_points(reindeer_stats, duration):
    points = [0] * len(reindeer_stats)

    for seconds in range(1, duration + 1):
        distances = [distance_at(reindeer, seconds) for reindeer in reindeer_stats]
        lead_distance = max(distances)

        for i, distance in enumerate(distances):
            if distance == lead_distance:
                points[i] += 1

    return points


print(max(race_points(processed_data, race_duration)))
