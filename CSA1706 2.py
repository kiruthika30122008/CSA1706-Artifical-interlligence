from collections import deque

graph = {
    1: [2, 7],
    2: [3, 6],
    3: [4, 5],
    4: [5],
    5: [6],
    6: [7],
    7: [8, 10],
    8: [9],
    9: [10],
    10: []
}

# BFS
def bfs(graph, start):
    visited = [start]
    queue = deque([start])

    while queue:
        node = queue.popleft()

        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.append(neighbour)
                queue.append(neighbour)

    return visited


# DFS
def dfs(graph, start):
    visited = []

    def traverse(node):
        visited.append(node)

        for neighbour in graph[node]:
            if neighbour not in visited:
                traverse(neighbour)

    traverse(start)
    return visited


# Main program
print("BFS Traversal:", bfs(graph, 1))
print("DFS Traversal:", dfs(graph, 1))
