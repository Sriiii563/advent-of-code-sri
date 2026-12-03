msg = 'ggrryogrr'

colors = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

current = 0
total = 0

for i in msg:
    target = colors[i]
    distance = (target - current) % 6

    if distance == 0:
        distance = 6

    total += distance
    current = target

print(total)
