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
        # Deduplicate items to prevent self-loops and double counting within same transaction
        unique_items = list(set(items))
        
        # Add nodes
        for item in unique_items:
            if not self.graph.has_node(item):
                self.graph.add_node(item)
        
        # Add edges for all pairs
        if len(unique_items) > 1:
            # Create all unique pairs
            pairs = itertools.combinations(unique_items, 2)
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

    def get_frequent_associations(self, min_weight):
        """
        Get all item pairs with co-occurrence frequency >= min_weight.
        
        Args:
            min_weight (int): Minimum frequency threshold.
            
        Returns:
            list: List of tuples ((item1, item2), weight), sorted by weight descending.
        """
        edges = []
        for u, v, data in self.graph.edges(data=True):
            if data['weight'] >= min_weight:
                edges.append(((u, v), data['weight']))
        
        # Sort by weight descending
        edges.sort(key=lambda x: x[1], reverse=True)
        return edges

    def get_top_bundles(self, n=3):
        """
        Get the top n most frequent product bundles (pairs).
        
        Args:
            n (int): Number of bundles to return.
            
        Returns:
            list: List of tuples ((item1, item2), weight).
        """
        return self.get_frequent_associations(min_weight=1)[:n]

    def get_recommendations(self, item, top_n=3):
        """
        Get top n recommendations for a given item based on co-occurrence.
        
        Args:
            item (str): The item to get recommendations for.
            top_n (int): Number of recommendations.
            
        Returns:
            list: List of tuples (recommended_item, weight).
        """
        if not self.graph.has_node(item):
            return []
            
        neighbors = []
        for neighbor in self.graph.neighbors(item):
            weight = self.graph[item][neighbor]['weight']
            neighbors.append((neighbor, weight))
            
        # Sort by weight descending
        neighbors.sort(key=lambda x: x[1], reverse=True)
        
        return neighbors[:top_n]
