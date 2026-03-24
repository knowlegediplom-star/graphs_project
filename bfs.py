from collections import deque


def bfs(graph, start_vertex):
    if start_vertex not in graph:
        return []

    visited = set()
    queue = deque([start_vertex])
    order = []

    while queue:
        vertex = queue.popleft()
        if vertex not in visited:
            visited.add(vertex)
            order.append(vertex)

            for neighbor in graph.get(vertex, []):
                if neighbor not in visited:
                    queue.append(neighbor)

    return order
