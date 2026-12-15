with open("2026/Day04/input.txt", "r") as f:
    line = "".join(f.read().splitlines())

for l in range(1, len(line)):
    for r in range(l):
        c = "?"
        for i in range(r, len(line), l):
            if line[i] == "?":
                continue
            if c == "?":
                c = line[i]
            elif c != line[i]:
                break
        else:
            continue
        break
    else:
        ans = l
        break
else:
    ans = len(line)

print(ans)
