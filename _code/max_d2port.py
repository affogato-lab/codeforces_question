import sys
from collections import deque

data = sys.stdin.read().strip().split()
if not data:
    exit(0)

# Parse first line
n_cities = int(data[0])
n_route = int(data[1])
n_product = int(data[2])

# Parse product cities: length n_cities
product_cities = list(map(int, data[3:3 + n_cities]))

# Build adjacency list
edges_start = 3 + n_cities
graph = [[] for _ in range(n_cities)]
for i in range(n_route):
    u = int(data[edges_start + 2*i]) - 1
    v = int(data[edges_start + 2*i + 1]) - 1
    graph[u].append(v)
    graph[v].append(u)

# BFS from city 0
dist = [-1] * n_cities
dist[0] = 0
q = deque([0])
while q:
    u = q.popleft()
    for v in graph[u]:
        if dist[v] == -1:  # unvisited
            dist[v] = dist[u] + 1
            q.append(v)

# Precompute: for each product p, track max distance
# product_max[p] = max distance to any city producing p
# Use 1-indexed products: index 1..n_product
product_max = [0] * (n_product + 1)  # ignore index 0

for city in range(n_cities):
    p = product_cities[city]
    if p <= n_product:  # safety
        d = dist[city]
        if d > product_max[p]:
            product_max[p] = d

# Output
res = []
for p in range(1, n_product + 1):
    res.append(str(product_max[p]))
print(" ".join(res))