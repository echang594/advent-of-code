from collections import Counter
import math

with open("2026/Day01/input.txt", "r") as f:
    nums = [int(x) for x in f.read().splitlines()]

bot_three = [x[0] for x in Counter(nums).most_common()[-3:]]
ans = math.prod(bot_three)
print(ans)
