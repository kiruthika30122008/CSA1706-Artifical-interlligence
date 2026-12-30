from collections import deque

# BFS Graph
bfs_graph = {
    0: [1],
    1: [3],
    2: [1],
    3: [2, 4],
    4: [5],
    5: [7],
    6: [4],
    7: [6]
}

# DFS Graph (neighbour order)
dfs_graph = {
    0: [1],
    1: [3],
    2: [1],
    3: [4, 2],
    4: [5, 6],
    5: [7],
    6: [4],
    7: [6]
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
print("BFS Traversal:", bfs(bfs_graph, 0))
print("DFS Traversal:", dfs(dfs_graph, 0))
