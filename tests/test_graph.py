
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

def test_get_frequent_associations():
    gm = GraphManager()
    gm.add_transaction(['milk', 'bread'])
    gm.add_transaction(['milk', 'bread'])
    gm.add_transaction(['milk', 'eggs'])
    
    # associations: (milk, bread): 2, (milk, eggs): 1
    assocs = gm.get_frequent_associations(min_weight=2)
    assert len(assocs) == 1
    assert assocs[0] == (('bread', 'milk'), 2) or assocs[0] == (('milk', 'bread'), 2)

def test_get_recommendations():
    gm = GraphManager()
    # A-B (2), A-C (1)
    gm.add_transaction(['A', 'B'])
    gm.add_transaction(['A', 'B'])
    gm.add_transaction(['A', 'C'])
    
    recs = gm.get_recommendations('A', top_n=2)
    assert len(recs) == 2
    assert recs[0][0] == 'B' # Most frequent
    assert recs[1][0] == 'C'

def test_get_top_bundles():
    gm = GraphManager()
    gm.add_transaction(['A', 'B'])
    gm.add_transaction(['A', 'B'])
    gm.add_transaction(['C', 'D'])
    
    # Top bundle should be A,B with weight 2
    bundles = gm.get_top_bundles(n=1)
    assert len(bundles) == 1
    assert set(bundles[0][0]) == {'A', 'B'}
    assert bundles[0][1] == 2

def test_disconnected_graph():
    gm = GraphManager()
    gm.add_transaction(['A', 'B'])
    gm.add_transaction(['C', 'D'])
    # Recommendations for A should not include C or D
    recs = gm.get_recommendations('A')
    assert len(recs) == 1
    assert recs[0][0] == 'B'

def test_empty_transaction():
    gm = GraphManager()
    gm.add_transaction([])
    assert len(gm.get_nodes()) == 0

def test_single_item_transaction():
    gm = GraphManager()
    gm.add_transaction(['A'])
    assert 'A' in gm.get_nodes()
    assert len(gm.get_edges()) == 0

def test_recommendation_nonexistent_item():
    gm = GraphManager()
    gm.add_transaction(['A', 'B'])
    recs = gm.get_recommendations('Z')
    assert recs == []

def test_self_loops_handling():
    # GraphManager shouldn't create self-loops from ['A', 'A']
    gm = GraphManager()
    gm.add_transaction(['A', 'A'])
    assert 'A' in gm.get_nodes()
    assert len(gm.get_edges()) == 0
