import math

with open("2026/Day08/input.txt", "r") as f:
    seed, start, length = [line.split()[-1] for line in f.read().splitlines()]

start = 100000000000000 + int(start) - 1
length = int(length)

mxn = math.ceil((-1 + math.sqrt(1 + 8 * (start + length - len(seed)))) / 2)
mxsz = len(seed) + mxn * (mxn + 1) // 2
ans = ""
for i in range(start, start + length):
    i = mxn - 1 + mxsz - 1 - i
    while i >= len(seed):
        n = math.ceil((-1 + math.sqrt(1 + 8 * (i + 1 - len(seed)))) / 2)
        sz = len(seed) + n * (n + 1) // 2
        i = n - 1 + sz - 1 - i
    ans += seed[i]

print(ans)
