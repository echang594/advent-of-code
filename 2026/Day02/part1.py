with open("2026/Day02/input.txt", "r") as f:
    program = f.read().strip()

pos = {c: i for i, c in enumerate("roygbv")}

ans = 0
i = 0
for c in program:
    print((pos[c] - i + 5) % 6 + 1)
    ans += (pos[c] - i + 5) % 6 + 1
    i = pos[c]

print(ans)
