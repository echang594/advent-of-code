with open("2026/Day03/input.txt", "r") as f:
    grid = f.read().splitlines()

ans = 0
n = len(grid)
for i in range(n):
    for j in range(n):
        if grid[i][j] == ".":
            continue
        for dy in range(min(j + 1, n - i)):
            for dx in range(1, min(n - j, n - i - dy)):
                if (
                    grid[i + dy][j + dx] == "#"
                    and grid[i + dx][j - dy] == "#"
                    and grid[i + dy + dx][j + dx - dy] == "#"
                ):
                    ans += 1

print(ans)
