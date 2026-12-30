from collections import deque

# Graph
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E', 'C'],
    'C': ['F', 'G'],
    'D': [],
    'E': ['C'],
    'F': [],
    'G': []
}

# Breadth First Search
def bfs(graph, start):
    visited = []
    queue = deque([start])

    while queue:
        node = queue.popleft()

        if node not in visited:
            visited.append(node)

            for neighbour in graph[node]:
                if neighbour not in visited:
                    queue.append(neighbour)

    return visited


# Depth First Search
def dfs(graph, start):
    visited = []

    def traverse(node):
        visited.append(node)

        for neighbour in graph[node]:
            if neighbour not in visited:
                traverse(neighbour)

    traverse(start)
    return visited


# Main Program
print("BFS Traversal:", bfs(graph, 'A'))
print("DFS Traversal:", dfs(graph, 'A'))
