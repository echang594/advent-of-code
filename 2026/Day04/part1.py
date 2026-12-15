with open("2026/Day04/input.txt", "r") as f:
    lines = f.read().splitlines()

ans = 0
for line in lines:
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
            ans += l
            break
    else:
        ans += len(line)

print(ans)
