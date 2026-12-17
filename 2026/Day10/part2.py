from collections import deque, defaultdict
import heapq
import math

with open("2026/Day10/input.txt", "r") as f:
    regions = f.read().split("\n\n")

dirs = [(0, -1), (0, 1), (-1, 0), (1, 0)]
ans = 1
for region in regions:
    region = region.split()
    starts = []
    shelters = []
    for i, line in enumerate(region):
        for j, c in enumerate(line):
            if c == "@":
                starts.append((i, j))
            elif c == "S":
                shelters.append((i, j))

    to_dest = {}
    for start, shelter in zip(starts, shelters):
        to_dest[shelter] = 0
        q = deque([shelter])
        while q:
            cy, cx = q.popleft()
            for dy, dx in dirs:
                ny, nx = cy + dy, cx + dx
                if region[ny][nx] != "#" and (ny, nx) not in to_dest:
                    to_dest[(ny, nx)] = to_dest[(cy, cx)] + 1
                    q.append((ny, nx))

    starts = tuple(starts)
    shelters = tuple(shelters)
    dist = defaultdict(lambda: math.inf)
    dist[starts] = 0
    q = [(0, 0, starts)]
    while q:
        _, d, curs = heapq.heappop(q)
        if d > dist[curs]:
            continue
        if curs == shelters:
            break
        for dy, dx in dirs:
            h = 0
            nxts = []
            for (cy, cx), (sy, sx) in zip(curs, shelters):
                ny, nx = cy + dy, cx + dx
                if region[ny][nx] == "#":
                    nxts.append((cy, cx))
                    h = max(h, to_dest[(cy, cx)])
                else:
                    nxts.append((ny, nx))
                    h = max(h, to_dest[(ny, nx)])
            nxts = tuple(nxts)
            if dist[nxts] > dist[curs] + 1:
                dist[nxts] = dist[curs] + 1
                heapq.heappush(q, (dist[nxts] + h, dist[nxts], nxts))
    ans *= dist[shelters]

print(ans)
