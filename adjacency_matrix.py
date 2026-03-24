def create_adjacency_matrix(edges):
    vertices = sorted(set([source for source, _ in edges] + [destination for _, destination in edges]))
    index_map = {vertex: i for i, vertex in enumerate(vertices)}

    matrix = [[0 for _ in vertices] for _ in vertices]

    for source, destination in edges:
        i = index_map[source]
        j = index_map[destination]
        matrix[i][j] = 1

    return vertices, matrix


def add_vertex_matrix(vertices, matrix, vertex):
    if vertex in vertices:
        return vertices, matrix

    vertices.append(vertex)
    for row in matrix:
        row.append(0)
    matrix.append([0] * len(vertices))
    return vertices, matrix


def add_edge_matrix(vertices, matrix, source, destination):
    if source not in vertices:
        vertices, matrix = add_vertex_matrix(vertices, matrix, source)
    if destination not in vertices:
        vertices, matrix = add_vertex_matrix(vertices, matrix, destination)

    i = vertices.index(source)
    j = vertices.index(destination)
    matrix[i][j] = 1
    return vertices, matrix
