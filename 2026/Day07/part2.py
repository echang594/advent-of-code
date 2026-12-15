import numpy as np

with open("2026/Day07/input.txt", "r") as f:
    lines = [line.split() for line in f.read().splitlines()]

mp = {}
for line in lines:
    for word in line:
        if word[0].isupper() and word not in mp:
            mp[word] = len(mp)
n = len(mp) * 2
A = []
b = []
for line in lines:
    a1 = [0] * n
    a2 = [0] * n
    match line[2]:
        case "at":
            a1[mp[line[0]] * 2] = 1
            a2[mp[line[0]] * 2 + 1] = 1
            bs = [int(x) for x in line[3].split(",")]
        case "between":
            a1[mp[line[0]] * 2] = -2
            a1[mp[line[3]] * 2] = 1
            a1[mp[line[5]] * 2] = 1
            a2[mp[line[0]] * 2 + 1] = -2
            a2[mp[line[3]] * 2 + 1] = 1
            a2[mp[line[5]] * 2 + 1] = 1
            bs = [0, 0]
        case _:
            a1[mp[line[0]] * 2] = 1
            a1[mp[line[4]] * 2] = -1
            a2[mp[line[0]] * 2 + 1] = 1
            a2[mp[line[4]] * 2 + 1] = -1
            bs = [int(x) for x in line[2].split(",")]
    A.extend([a1, a2])
    b.extend(bs)

x, *_ = np.linalg.lstsq(A, b)
ans = x[mp["X"] * 2 : mp["X"] * 2 + 2]
print(",".join(str(round(x)) for x in ans))
