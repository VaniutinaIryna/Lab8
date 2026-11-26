import sys
import math

g, h, q = [int(i) for i in input().split()]
m = math.isqrt(q) + 1

baby_steps = {}
current = h % q
for j in range(m):
    if current not in baby_steps:
        baby_steps[current] = j
    current = (current * g) % q

giant_stride = pow(g, m, q)
current = giant_stride

for i in range(1, m + 1):
    if current in baby_steps:
        x = i * m - baby_steps[current]
        if x > 1:
            print(x)
            break
    current = (current * giant_stride) % q
