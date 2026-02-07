"""
Graph Traversals + Core Graph Algorithms
"""

from typing import List
from collections import deque, defaultdict


"""
-----------------------------------
1. DFS Traversal (Recursive)
-----------------------------------
"""

def dfs(graph, node, visited):
    visited.add(node)
    for nei in graph[node]:
        if nei not in visited:
            dfs(graph, nei, visited)


"""
-----------------------------------
2. BFS Traversal
-----------------------------------
"""

def bfs(graph, start):
    visited = {start}
    q = deque([start])

    while q:
        node = q.popleft()
        for nei in graph[node]:
            if nei not in visited:
                visited.add(nei)
                q.append(nei)


"""
-----------------------------------
3. Number of Islands (Grid DFS)
LeetCode #200
-----------------------------------
"""

def numIslands(grid: List[List[str]]) -> int:
    rows, cols = len(grid), len(grid[0])
    count = 0

    def dfs(r, c):
        if r<0 or c<0 or r>=rows or c>=cols or grid[r][c]=="0":
            return
        grid[r][c] = "0"
        dfs(r+1,c); dfs(r-1,c); dfs(r,c+1); dfs(r,c-1)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1":
                count += 1
                dfs(r, c)

    return count

# Time: O(mn)
# Space: O(mn)


"""
-----------------------------------
4. Dijkstra's Algorithm (Shortest Path)
-----------------------------------
"""

import heapq

def dijkstra(n, edges, src):
    graph = defaultdict(list)
    for u, v, w in edges:
        graph[u].append((v, w))

    dist = [float('inf')] * n
    dist[src] = 0
    heap = [(0, src)]

    while heap:
        d, node = heapq.heappop(heap)
        if d > dist[node]:
            continue
        for nei, w in graph[node]:
            if dist[node] + w < dist[nei]:
                dist[nei] = dist[node] + w
                heapq.heappush(heap, (dist[nei], nei))

    return dist

# Time: O((V + E) log V)
# Space: O(V + E)


"""
-----------------------------------
5. Union Find (Cycle Detection)
-----------------------------------
"""

class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        self.parent[self.find(x)] = self.find(y)
