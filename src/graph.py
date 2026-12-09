edge_contains = "contains"
edge_symlink = "symlink"

class GraphEdge:
    def __init__(self, source_id, destination_id, edge_type):
        self.source_id = source_id
        self.destination_id = destination_id
        self.edge_type = edge_type

def _without (edges, unwanted):
    return [edge for edge in edges if edge is not unwanted]

def _only_type(edges, edge_type):
    if edge_type is None:
        return list(edges)
    return [edge for edge in edges if edge.edge_type == edge_type]

class directed_graph:
    def __init__(self):
        self.outgoing = []
        self.incoming = []

    def add_node(self, node_id):
        if node_id != len(self.outgoing):
            raise ValueError("node id salah {len(self.outgoing)}")
        self.outgoing.append([])
        self.incoming.append([])

def add_edge(self, source_id, destination_id, edge_type):
    edge = GraphEdge(source_id, destination_id, edge_type)
    self.outgoing[source_id].append(edge)
    self.incoming[destination_id].append(edge)

def remove_edge_involving(self, node_id):
    for edge in self.outgoing[node_id]:
        self.incoming[edge.destination_id] = _without(self.incoming[edge.destination_id], edge)
    for edge in self.incoming[node_id]:
        self.outgoing[edge.source_id] = _without(self.outgoing[edge.source_id], edge)
        self.outgoing[node_id] = []
        self.incoming[node_id] = []

def get_outgoing_edges(self, source_id, edge_type=None):
    return _only_type(self.outgoing[source_id], edge_type)

def get_incoming(self, destination_id, edge_type=None):
    return _only_type(self.incoming[destination_id], edge_type)

def edge_counts(self):
    return sum(len(edges) for edges in self.outgoing)