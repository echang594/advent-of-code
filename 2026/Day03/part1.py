with open("2026/Day03/input.txt", "r") as f:
    grid = f.read().splitlines()

ans = 0
n = len(grid)
for i in range(n):
    for j in range(n):
        if grid[i][j] == ".":
            continue
        for k in range(1, min(i, j) + 1):
            if grid[i - k][j - k] == "#" and grid[i - k][j] == "#" and grid[i][j - k] == "#":
                ans += 1

print(ans)
