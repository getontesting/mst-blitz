import glob

f, = glob.glob('/input/*')
data = open(f, 'rb').read()
it = iter(data.split())
n = int(next(it)); m = int(next(it))

# One int per edge, (w << 32) | (u << 16) | v: sorting plain ints is far
# faster than sorting tuples, and 50,000 vertices fit in 16 bits.
edges = [(int(w) << 32) | (int(u) << 16) | int(v)
         for u, v, w in zip(it, it, it)]
edges.sort()

# Union by size with negative roots: the union is one compare and one add,
# and without path halving it stays faster on 1e5 edges than ranking does.
p = [-1] * n
total = 0
used = 0
for e in edges:
    v = e & 65535
    x = (e >> 16) & 65535
    while p[x] >= 0:
        x = p[x]
    while p[v] >= 0:
        v = p[v]
    if x != v:
        if p[x] > p[v]:
            x, v = v, x
        p[x] += p[v]
        p[v] = x
        total += e >> 32
        used += 1
        if used == n - 1:
            break

open(f.replace('in', 'out'), 'w').write(str(total if used == n - 1 or n == 1 else -1))
