def count_squares(grid: list[str]) -> int:
    if not grid or not grid[0]:
        return 0

    m = len(grid)
    n = len(grid[0])
    count = 0

    for y in range(m):
        for x in range(n):

            # Starting corner must contain #
            if grid[y][x] != '#':
                continue

            # First side vector = (a, b)
            for a in range(1, n):
                for b in range(m):

                    # Calculate the other three corners
                    x2, y2 = x + a, y + b
                    x3, y3 = x - b, y + a
                    x4, y4 = x + a - b, y + a + b

                    # Check boundaries
                    if not (
                        0 <= x2 < n and 0 <= y2 < m and
                        0 <= x3 < n and 0 <= y3 < m and
                        0 <= x4 < n and 0 <= y4 < m
                    ):
                        continue

                    # Check all remaining corners
                    if (
                        grid[y2][x2] == '#' and
                        grid[y3][x3] == '#' and
                        grid[y4][x4] == '#'
                    ):
                        count += 1

    return count

with open("trees.txt") as f:
    trees = [list(line.strip()) for line in f if line.strip()]

x = count_squares(trees)
print(x)