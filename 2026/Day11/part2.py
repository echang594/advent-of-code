import operator
import bisect

with open("2026/Day11/input.txt", "r") as f:
    lines = f.read().splitlines()

accs = [(2026, 1)]
for line in reversed(lines):
    line = line.split()
    if line[3] == "+":
        neg = False
        arg = int(line[4])
    else:
        neg = True
        arg = int(line[2])
    if len(line) == 5:
        if neg:
            accs = [(arg - acc - l + 1, l) for acc, l in reversed(accs)]
        else:
            accs = [(acc - arg, l) for acc, l in accs]
    else:
        lt = line[7] == "<"
        oth = int(line[8])
        accs2 = []
        if lt:
            for acc, l in accs:
                if acc >= oth:
                    accs2.append((acc, l))
                elif acc + l - 1 >= oth:
                    accs2.append((oth, l - oth + acc))
            if neg:
                for acc, l in accs:
                    if arg - acc < oth:
                        accs2.append((arg - acc - l + 1, l))
                    elif arg - acc - l + 1 < oth:
                        accs2.append((arg - acc - l + 1, oth - arg + acc + l - 1))
            else:
                for acc, l in accs:
                    if acc + l - 1 - arg < oth:
                        accs2.append((acc - arg, l))
                    elif acc - arg < oth:
                        accs2.append((acc - arg, oth - acc + arg))
        else:
            for acc, l in accs:
                if acc + l - 1 <= oth:
                    accs2.append((acc, l))
                elif acc <= oth:
                    accs2.append((acc, oth - acc + 1))
            if neg:
                for acc, l in accs:
                    if arg - acc - l + 1 > oth:
                        accs2.append((arg - acc - l + 1, l))
                    elif arg - acc > oth:
                        accs2.append((oth + 1, arg - acc - oth))
            else:
                for acc, l in accs:
                    if acc - arg > oth:
                        accs2.append((acc - arg, l))
                    elif acc + l - 1 - arg > oth:
                        accs2.append((oth + 1, acc + l - 1 - arg - oth))
        accs2 = sorted(accs2)
        accs = [accs2[0]]
        for acc, l in accs2[1:]:
            if acc <= accs[-1][0] + accs[-1][1]:
                accs[-1] = (accs[-1][0], acc + l - accs[-1][0])
            else:
                accs.append((acc, l))

print(sum(l for _, l in accs))
