from collections import defaultdict, deque
import math

with open("2026/Day06/input.txt", "r") as f:
    lines = f.read().splitlines()

adj = defaultdict(list)
for line in lines:
    a, bs = line.split("-")
    a = int(a)
    bs = [int(x) for x in bs.split(",")]
    for b in bs:
        adj[a].append(b)
        adj[b].append(a)

n = int(math.sqrt(len(adj)))
grid = [[-1] * n for _ in range(n)]
corners = [a for a in adj if len(adj[a]) == 2]
grid[0][0] = corners[0]
grid[0][1] = adj[corners[0]][0]
grid[1][0] = adj[corners[0]][1]
for i in range(2, n):
    for j in adj[grid[0][i - 1]]:
        if j != grid[0][i - 2] and len(adj[j]) <= 3:
            grid[0][i] = j
            break
    for j in adj[grid[i - 1][0]]:
        if j != grid[i - 2][0] and len(adj[j]) <= 3:
            grid[i][0] = j
            break

coords = [(47, 30), (29, 59), (56, 35)]
pos = [None] * 3

for i in range(1, n):
    for j in range(1, n):
        s = set(adj[grid[i - 1][j]])
        s.intersection_update(adj[grid[i][j - 1]])
        s.remove(grid[i - 1][j - 1])
        grid[i][j] = s.pop()
        if grid[i][j] <= 3:
            pos[grid[i][j] - 1] = (i, j)

flip = False
rot = 0
for _ in range(2):
    for _ in range(4):
        if (
            pos[1][0] - pos[0][0] == coords[1][0] - coords[0][0]
            and pos[1][1] - pos[0][1] == coords[1][1] - coords[0][1]
            and pos[2][0] - pos[0][0] == coords[2][0] - coords[0][0]
            and pos[2][1] - pos[0][1] == coords[2][1] - coords[0][1]
        ):
            break
        rot += 1
        pos = [(j, -i) for i, j in pos]
    else:
        rot = 0
        flip = True
        pos = [(i, -j) for i, j in pos]
        continue
    break

if flip:
    grid = grid[::-1]
for _ in range(rot):
    grid = [list(row) for row in zip(*grid[::-1])]

pos = None
ans = None
for i in range(n):
    for j in range(n):
        if grid[i][j] == 1:
            pos = (i, j)
        elif grid[i][j] == 2026:
            ans = (i, j)

ans = (ans[0] - pos[0] + coords[0][0], ans[1] - pos[1] + coords[0][1])
print(",".join(str(x) for x in ans))
