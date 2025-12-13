
import pytest
from src.graph_manager import GraphManager

def test_initialization():
    gm = GraphManager()
    assert gm.get_nodes() == []
    assert gm.get_edges() == []

def test_add_transaction_single_item():
    gm = GraphManager()
    gm.add_transaction(['milk'])
    assert 'milk' in gm.get_nodes()
    assert len(gm.get_edges()) == 0

def test_add_transaction_pair():
    gm = GraphManager()
    gm.add_transaction(['milk', 'bread'])
    assert 'milk' in gm.get_nodes()
    assert 'bread' in gm.get_nodes()
    assert gm.get_edge_weight('milk', 'bread') == 1

def test_add_transaction_multiple_items():
    gm = GraphManager()
    gm.add_transaction(['milk', 'bread', 'eggs'])
    # Should form a triangle (clique)
    assert gm.get_edge_weight('milk', 'bread') == 1
    assert gm.get_edge_weight('milk', 'eggs') == 1
    assert gm.get_edge_weight('bread', 'eggs') == 1

def test_add_transaction_frequency_update():
    gm = GraphManager()
    gm.add_transaction(['milk', 'bread'])
    gm.add_transaction(['milk', 'bread'])
    assert gm.get_edge_weight('milk', 'bread') == 2
