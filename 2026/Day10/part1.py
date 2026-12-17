from collections import deque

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
    region_ans = 0
    for start, shelter in zip(starts, shelters):
        dist = {start: 0}
        q = deque([start])
        while q:
            cy, cx = q.popleft()
            for dy, dx in dirs:
                ny, nx = cy + dy, cx + dx
                if region[ny][nx] != "#" and (ny, nx) not in dist:
                    dist[(ny, nx)] = dist[(cy, cx)] + 1
                    q.append((ny, nx))
        region_ans += dist[shelter]
    ans *= region_ans

print(ans)
