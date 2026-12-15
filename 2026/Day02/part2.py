from collections import Counter

with open("2026/Day02/input.txt", "r") as f:
    program = f.read().strip()

pos = {c: i for i, c in enumerate("roygbv")}
count = Counter(program)

ans = 0
i = 0
for c in "rvbgyo":
    if not count[c]:
        continue
    ans += (pos[c] - i + 5) % 6 + 1 + (count[c] - 1) * 6
    i = pos[c]
print(ans)
