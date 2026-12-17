with open("2026/Day11/input.txt", "r") as f:
    lines = f.read().splitlines()

acc = 2026
for line in lines:
    line = line.split()
    if len(line) == 9 and (
        line[7] == "<" and acc >= int(line[8]) or line[7] == ">" and acc <= int(line[8])
    ):
        continue
    if line[3] == "+":
        acc += int(line[4])
    else:
        acc = int(line[2]) - acc

print(acc)
