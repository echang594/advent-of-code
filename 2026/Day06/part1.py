from collections import defaultdict, deque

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


corners = [a for a in adj if len(adj[a]) == 2]


def dist_from(start):
    dist = {start: 0}
    q = deque([start])
    while q:
        cur = q.popleft()
        for nxt in adj[cur]:
            if nxt not in dist:
                dist[nxt] = dist[cur] + 1
                q.append(nxt)
    return dist


dists = [dist_from(corner) for corner in corners]
max_dist = max(dists[0].values())
half_dist = max_dist // 2
for a in adj:
    if all(dist[a] == half_dist for dist in dists):
        ans = a
        break

print(a)
