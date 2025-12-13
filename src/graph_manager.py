import networkx as nx
import itertools

class GraphManager:
    def __init__(self):
        """Initialize an empty graph."""
        self.graph = nx.Graph()

    def add_transaction(self, items):
        """
        Add a transaction to the graph.
        Nodes are items, edges represent co-occurrence.
        
        Args:
            items (list): List of item names in the transaction.
        """
        # Add nodes
        for item in items:
            if not self.graph.has_node(item):
                self.graph.add_node(item)
        
        # Add edges for all pairs
        if len(items) > 1:
            # Create all unique pairs
            pairs = itertools.combinations(items, 2)
            for u, v in pairs:
                if self.graph.has_edge(u, v):
                    self.graph[u][v]['weight'] += 1
                else:
                    self.graph.add_edge(u, v, weight=1)

    def get_nodes(self):
        """Return a list of all nodes in the graph."""
        return list(self.graph.nodes())

    def get_edges(self):
        """Return a list of all edges in the graph."""
        return list(self.graph.edges())

    def get_edge_weight(self, u, v):
        """
        Get weight of the edge between u and v.
        Returns 0 if edge does not exist.
        """
        if self.graph.has_edge(u, v):
            return self.graph[u][v]['weight']
        return 0
