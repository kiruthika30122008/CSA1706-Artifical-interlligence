from collections import deque

graph = {
    1: [2, 3],
    2: [1, 5, 6],
    3: [1, 6, 7, 4],
    4: [3, 8],
    5: [2],
    6: [2, 3],
    7: [3, 8],
    8: [7, 4]
}

# BFS Algorithm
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


# DFS Algorithm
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
print("BFS Traversal:", bfs(graph, 1))
print("DFS Traversal:", dfs(graph, 1))
