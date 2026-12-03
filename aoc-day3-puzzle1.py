
with open("trees.txt") as f:
    trees = [list(line.strip()) for line in f if line.strip()]

def solve(grid):
    rows = len(grid)
    count = 0

    for r in range(rows):
        for c in range(len(grid[r])):

            if grid[r][c] != '#':
                continue

            max_distance = min(rows - r, len(grid[r]) - c)

            for d in range(1, max_distance):

                # Check bottom row boundary
                if c + d >= len(grid[r + d]):
                    continue

                # Check remaining three corners
                if (grid[r][c+d] == '#' and
                    grid[r+d][c] == '#' and
                    grid[r+d][c+d] == '#'):

                    count += 1

    return count


print("Total squares:", solve(trees))
