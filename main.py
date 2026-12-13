import sys
import os

if len(sys.argv) > 1:
    name = sys.argv[1]
else:
    files = os.listdir('/input')
    name = files[0][:-3]

data = open('/input/' + name + '.in', 'rb').read().split()
n = int(data[0])
m = int(data[1])

it = iter(data[2:2 + 3 * m])
edges = [(int(w) << 32) | (int(u) << 16) | int(v) for u, v, w in zip(it, it, it)]

edges.sort()

p = [-1] * n

total = 0
taken = 0
for e in edges:
    v = e & 65535
    u = (e >> 16) & 65535
    w = e >> 32
    while p[u] >= 0:
        u = p[u]
    while p[v] >= 0:
        v = p[v]
    if u != v:
        if p[u] > p[v]:
            u, v = v, u
        p[u] += p[v]
        p[v] = u
        total += w
        taken += 1
        if taken == n - 1:
            break

if n == 1:
    result = 0
elif taken < n - 1:
    result = -1
else:
    result = total

with open('/output/' + name + '.out', 'w') as f:
    f.write(str(result) + '\n')
