with open("2026/Day08/input.txt", "r") as f:
    seed, start, length = [line.split()[-1] for line in f.read().splitlines()]

seed += seed[0]
start = int(start) - 1
length = int(length)

n = 2
while len(seed) < start + length:
    seed += seed[2 * n - 2 : n - 2 : -1]
    n += 1

print(seed[start : start + length])
