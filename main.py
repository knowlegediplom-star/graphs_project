from directed_graph import DirectedGraph
from bfs import bfs
from adjacency_matrix import create_adjacency_matrix, add_vertex_matrix, add_edge_matrix
from adjacency_list import create_adjacency_list, add_vertex_list, add_edge_list


def matrix_to_string(vertices, matrix):
    lines = []
    lines.append("  " + " ".join(map(str, vertices)))
    for vertex, row in zip(vertices, matrix):
        lines.append(f"{vertex} {row}")
    return "\n".join(lines)


def adjacency_list_to_string(graph):
    lines = []
    for vertex, neighbors in graph.items():
        lines.append(f"{vertex}: {neighbors}")
    return "\n".join(lines)


def main():
    lines = []

    edges = [
        ("A", "B"),
        ("A", "C"),
        ("B", "D"),
        ("C", "D"),
        ("D", "E"),
    ]

    lines.append("1. Проверка класса DirectedGraph")
    graph = DirectedGraph()
    for source, destination in edges:
        graph.add_edge(source, destination)
    lines.append(str(graph))
    lines.append("")

    lines.append("2. Обход графа в ширину (BFS)")
    bfs_result = bfs(graph.adjacency_list, "A")
    lines.append(f"BFS от вершины A: {bfs_result}")
    lines.append("")

    lines.append("3. Матрица смежности")
    vertices, matrix = create_adjacency_matrix(edges)
    lines.append("Исходная матрица:")
    lines.append(matrix_to_string(vertices, matrix))
    lines.append("")
    vertices, matrix = add_vertex_matrix(vertices, matrix, "F")
    vertices, matrix = add_edge_matrix(vertices, matrix, "E", "F")
    lines.append("После добавления вершины F и ребра E -> F:")
    lines.append(matrix_to_string(vertices, matrix))
    lines.append("")

    lines.append("4. Список смежности")
    adjacency_list = create_adjacency_list(edges)
    lines.append("Исходный список смежности:")
    lines.append(adjacency_list_to_string(adjacency_list))
    lines.append("")
    adjacency_list = add_vertex_list(adjacency_list, "F")
    adjacency_list = add_edge_list(adjacency_list, "E", "F")
    lines.append("После добавления вершины F и ребра E -> F:")
    lines.append(adjacency_list_to_string(adjacency_list))
    lines.append("")

    lines.append("5. Вывод")
    lines.append("DirectedGraph позволяет добавлять вершины и ребра.")
    lines.append("BFS обходит ориентированный граф по уровням.")
    lines.append("Матрица смежности и список смежности показывают два способа представления графа.")

    result_text = "\n".join(lines)

    with open("results.txt", "w", encoding="utf-8") as file:
        file.write(result_text)

    print(result_text)


if __name__ == "__main__":
    main()
