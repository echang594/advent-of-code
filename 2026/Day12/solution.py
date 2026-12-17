from collections import deque, defaultdict
import heapq
import math

with open("2026/Day12/input.txt", "r") as f:
    rooms = f.read().split("\n\n\n")


rgrids = {}
mgrids = {}
for room in rooms:
    c, r, m = room.split("\n\n")
    c = c[-3]
    rgrids[c] = r.splitlines()
    mgrids[c] = m.splitlines()

n = len(rgrids["T"])
dirs = ((0, -1), (-1, 0), (0, 1), (1, 0))
starts = ((n // 2, 0), (0, n // 2), (n // 2, n - 1), (n - 1, n // 2))


def bfs(grid, d, res):
    dist = {starts[d]: 0}
    q = deque([starts[d]])
    while q:
        cy, cx = q.popleft()
        for dy, dx in dirs:
            ny, nx = cy + dy, cx + dx
            if ny < 0 or ny >= n or nx < 0 or nx >= n or grid[ny][nx] == "#":
                continue
            if (ny, nx) not in dist:
                dist[(ny, nx)] = dist[(cy, cx)] + 1
                q.append((ny, nx))
    for i in range(4):
        if i != d and starts[i] in dist:
            res[i] = dist[starts[i]]


dist = {}
for c, grid in mgrids.items():
    dist[c] = {}
    for i in range(4):
        dist[c][i] = {}
        bfs(grid, i, dist[c][i])


def dijkstra(grid, cost, d, res):
    dist = defaultdict(lambda: math.inf)
    dist[(starts[d], d)] = 0
    q = [(0, starts[d], d)]
    while q:
        cdist, (cy, cx), cdir = heapq.heappop(q)
        if cdist > dist[((cy, cx), cdir)]:
            continue
        ndir = (cdir + 2) % 4
        dy, dx = dirs[cdir]
        ny, nx = cy + dy, cx + dx
        if 0 <= ny < n and 0 <= nx < n:
            if dist[((ny, nx), ndir)] > dist[((cy, cx), cdir)] + 1:
                dist[((ny, nx), ndir)] = dist[((cy, cx), cdir)] + 1
                heapq.heappush(q, (dist[((ny, nx), ndir)], (ny, nx), ndir))
        for i, c in cost[grid[cy][cx]][cdir].items():
            if dist[((cy, cx), i)] > dist[((cy, cx), cdir)] + c:
                dist[((cy, cx), i)] = dist[((cy, cx), cdir)] + c
                heapq.heappush(q, (dist[((cy, cx), i)], (cy, cx), i))
    for i in range(4):
        if i != d and (starts[i], i) in dist:
            res[i] = dist[(starts[i], i)]


for i in range(9):
    dist2 = {}
    for c, grid in rgrids.items():
        dist2[c] = {}
        for i in range(4):
            dist2[c][i] = {}
            dijkstra(grid, dist, i, dist2[c][i])
    dist = dist2

ans = dist["T"][0][2]
print(ans)
