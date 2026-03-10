# QIYIN MASALA: Topological Sort + Cycle aniqlash (Kahn algoritmi)

import sys
from collections import deque

input = sys.stdin.readline

n, m = map(int, input().split())

g = [[] for _ in range(n)]
indeg = [0]*n

for _ in range(m):
    u, v = map(int, input().split())
    g[u].append(v)
    indeg[v] += 1

q = deque()

for i in range(n):
    if indeg[i] == 0:
        q.append(i)

order = []

while q:
    u = q.popleft()
    order.append(u)

    for v in g[u]:
        indeg[v] -= 1
        if indeg[v] == 0:
            q.append(v)

if len(order) != n:
    print("CYCLE")
else:
    print(*order)
