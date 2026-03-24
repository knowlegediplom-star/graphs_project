class DirectedGraph:
    def __init__(self):
        self.adjacency_list = {}

    def add_vertex(self, vertex):
        if vertex not in self.adjacency_list:
            self.adjacency_list[vertex] = []

    def add_edge(self, source, destination):
        self.add_vertex(source)
        self.add_vertex(destination)
        self.adjacency_list[source].append(destination)

    def __str__(self):
        lines = []
        for vertex, neighbors in self.adjacency_list.items():
            lines.append(f"{vertex}: {neighbors}")
        return "\n".join(lines)
