def create_adjacency_list(edges):
    graph = {}

    for source, destination in edges:
        if source not in graph:
            graph[source] = []
        if destination not in graph:
            graph[destination] = []
        graph[source].append(destination)

    return graph


def add_vertex_list(graph, vertex):
    if vertex not in graph:
        graph[vertex] = []
    return graph


def add_edge_list(graph, source, destination):
    add_vertex_list(graph, source)
    add_vertex_list(graph, destination)
    graph[source].append(destination)
    return graph
