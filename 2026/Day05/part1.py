import operator
from collections import deque

with open("2026/Day05/input.txt", "r") as f:
    buttons = f.read().split()


def append(num):
    return lambda n: n * 10 + num


def arithmetic(num, op):
    return lambda n: op(n, num)


def replace(a, b):
    return lambda n: int(str(n).replace(a, b))


def octal(n):
    return int(oct(n)[2:])


def bksp(n):
    return n // 10


ops = []
for button in buttons:
    button = button[1:-1]
    if button == "bksp":
        ops.append(bksp)
    elif button == "oct":
        ops.append(octal)
    elif button[0] == "*":
        ops.append(arithmetic(int(button[1:]), operator.mul))
    elif button[0] == "/":
        ops.append(arithmetic(int(button[1:]), operator.floordiv))
    elif "->" in button:
        idx = button.find("->")
        ops.append(replace(button[:idx], button[idx + 2 :]))
    else:
        ops.append(append(int(button)))

visited = {0: 0}
q = deque([0])
while q:
    n = q.popleft()
    if visited[n] == 3:
        continue
    for op in ops:
        m = op(n)
        if m not in visited:
            visited[m] = visited[n] + 1
            q.append(m)

print(sum(visited))
