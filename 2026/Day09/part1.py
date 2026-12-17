with open("2026/Day09/input.txt", "r") as f:
    grid = [list(line) for line in f.read().splitlines()]


def dfs(i, j):
    if i < 0 or i >= n or j < 0 or j >= n or grid[i][j] != ".":
        return
    top = (
        0
        if i - 1 < 0 or grid[i - 1][j] in ["#", "-", "J", "L"]
        else 1 if grid[i - 1][j] == "." else 2
    )
    bot = (
        0
        if i + 1 >= n or grid[i + 1][j] in ["#", "-", "7", "F"]
        else 1 if grid[i + 1][j] == "." else 2
    )
    left = (
        0
        if j - 1 < 0 or grid[i][j - 1] in ["#", "|", "7", "J"]
        else 1 if grid[i][j - 1] == "." else 2
    )
    right = (
        0
        if j + 1 >= n or grid[i][j + 1] in ["#", "|", "F", "L"]
        else 1 if grid[i][j + 1] == "." else 2
    )
    if top == 2 and bot == 2 or left == 0 and right == 0:
        grid[i][j] = "|"
    elif top == 2 and left == 2 or bot == 0 and right == 0:
        grid[i][j] = "J"
    elif top == 2 and right == 2 or bot == 0 and left == 0:
        grid[i][j] = "L"
    elif bot == 2 and left == 2 or top == 0 and right == 0:
        grid[i][j] = "7"
    elif bot == 2 and right == 2 or top == 0 and left == 0:
        grid[i][j] = "F"
    elif left == 2 and right == 2 or top == 0 and bot == 0:
        grid[i][j] = "-"
    else:
        return
    dfs(i - 1, j)
    dfs(i + 1, j)
    dfs(i, j - 1)
    dfs(i, j + 1)


n = len(grid)
for i in range(n):
    for j in range(n):
        dfs(i, j)

print_time = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
ans = 0
for i in range(n):
    for j in range(n):
        if grid[i][j] not in ["#", "."]:
            ans += print_time[grid[i][j]] * (1 + i + j * 1000)

print(ans)
