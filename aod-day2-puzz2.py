from collections import Counter
msg = 'ggrryogrr'
colors = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

def solve(msg):
    remaining = Counter(msg)

    current = 0
    total = 0

    for _ in range(len(msg)):
        best_color = None
        max_distance = -1

        for color, count in remaining.items():
            if count > 0:
                target = colors[color]
                distance = (target - current) % 6

                if distance == 0:
                    distance = 6

                if distance > max_distance:
                    max_distance = distance
                    best_color = color

        total += max_distance
        current = colors[best_color]
        remaining[best_color] -= 1

    return total


print(solve(msg))  