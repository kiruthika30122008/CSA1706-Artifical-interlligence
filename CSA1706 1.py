from collections import deque

graph = {
    1: [2, 3],
    2: [1, 4, 5],
    3: [1],
    4: [2, 5],
    5: [2, 4]
}

# BFS
def bfs(start):
    visited = set()
    queue = deque([start])
    
    while queue:
        node = queue.popleft()
        
        if node not in visited:
            print(node, end=" ")
            visited.add(node)
            
            for neighbour in graph[node]:
                if neighbour not in visited:
                    queue.append(neighbour)

# DFS
def dfs(node, visited=None):
    if visited is None:
        visited = set()
    
    if node not in visited:
        print(node, end=" ")
        visited.add(node)
        
        for neighbour in graph[node]:
            dfs(neighbour, visited)

print("BFS Traversal:")
bfs(1)

print("\nDFS Traversal:")
dfs(1)
