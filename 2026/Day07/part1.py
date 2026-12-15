from collections import defaultdict

with open("2026/Day07/input.txt", "r") as f:
    lines = f.read().splitlines()

coords = {}
reqs = {}
for line in lines:
    line = line.split()
    match line[2]:
        case "at":
            coords[line[0]] = tuple(int(x) for x in line[3].split(","))
        case "between":
            reqs[line[0]] = (0, line[3], line[5])
        case _:
            reqs[line[0]] = (1, line[4], tuple(int(x) for x in line[2].split(",")))


def find_coords(a):
    if a in coords:
        return coords[a]
    if reqs[a][0] == 0:
        b = find_coords(reqs[a][1])
        c = find_coords(reqs[a][2])
        coords[a] = ((b[0] + c[0]) // 2, (b[1] + c[1]) // 2)
        return coords[a]
    else:
        b = find_coords(reqs[a][1])
        coords[a] = (b[0] + reqs[a][2][0], b[1] + reqs[a][2][1])
        return coords[a]


ans = find_coords("SHOVEL")
print(",".join(str(x) for x in ans))
