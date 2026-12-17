with open("2026/Day09/input.txt", "r") as f:
    board = [line for line in f.read().splitlines()]

all_dirs = {1, -1, 1j, -1j}
trace_dirs = {
    "#": set(),
    ".": all_dirs,
    "|": {-1j, 1j},
    "-": {-1, 1},
    "7": {-1, 1j},
    "F": {1, 1j},
    "J": {-1, -1j},
    "L": {1, -1j},
}
print_time = [(trace_dirs[trace], time) for trace, time in zip("|-F7LJ", [2, 3, 5, 7, 11, 13])]
n = len(board)
grid = {j + i * 1j: trace_dirs[board[i][j]] for i in range(n) for j in range(n)}
diff = True
while diff:
    diff = False
    for cur, dirs in grid.items():
        if dirs == 2:
            continue
        allowed = {d for d in dirs if -d in grid.get(cur + d, ())}
        forced = {d for d in allowed if len(grid[cur + d]) == 2}
        if len(forced) == 2:
            allowed = forced
        elif len(forced) == 1 and len(allowed) > 2:
            nxt, prev = cur + next(iter(forced)), cur
            while len(grid[nxt]) == 2:
                nxt, prev = nxt + next(iter(grid[nxt] - {prev - nxt})), nxt
            allowed.discard(nxt - cur)
        grid[cur] = allowed
        if len(allowed) < len(dirs):
            diff = True

ans = 0
for cur, dirs in grid.items():
    for ds, time in print_time:
        if ds == dirs:
            ans += time * (1 + int(cur.imag) + int(cur.real) * 1000)
            break

print(ans)
