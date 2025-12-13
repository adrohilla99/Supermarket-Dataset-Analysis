import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import sys
import os

# Add project root to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.graph_manager import GraphManager
from src.utils import load_transactions

# Page Config
st.set_page_config(page_title="Supermarket Analysis", layout="wide")

st.title("Supermarket Network Analysis")

# Initialize Graph Manager
@st.cache_resource
def get_graph_manager():
    gm = GraphManager()
    csv_path = "Supermarket_dataset_PAI.csv"
    if os.path.exists(csv_path):
        transactions = load_transactions(csv_path)
        for t in transactions:
            gm.add_transaction(t)
    return gm

gm = get_graph_manager()

# Sidebar - Recommendations
st.sidebar.header("Recommendations")
all_items = sorted(gm.get_nodes())
selected_item = st.sidebar.selectbox("Select an item:", all_items)

if selected_item:
    recs = gm.get_recommendations(selected_item)
    st.sidebar.subheader(f"Recommended with {selected_item}:")
    for item, weight in recs:
        st.sidebar.write(f"- **{item}** (Freq: {weight})")

st.sidebar.markdown("---")
st.sidebar.header("Check Co-purchase")
item1 = st.sidebar.selectbox("Item 1:", all_items, key="i1")
item2 = st.sidebar.selectbox("Item 2:", all_items, key="i2")

if st.sidebar.button("Check"):
    if item1 == item2:
        st.sidebar.warning("Select different items.")
    else:
        weight = gm.get_edge_weight(item1, item2)
        if weight > 0:
            st.sidebar.success(f"Yes! Bought together **{weight}** times.")
        else:
            st.sidebar.error("Rarely or never bought together.")

# Main Layout with Tabs
tab1, tab2, tab3 = st.tabs(["Analysis", "Network Visualization", "About"])

with tab1:
    st.subheader("Top Product Bundles")
    top_n = st.slider("Number of bundles", 3, 20, 5)
    bundles = gm.get_top_bundles(n=top_n)
    for bundle, weight in bundles:
        st.write(f"- {bundle[0]} + {bundle[1]} (Freq: {weight})")

with tab2:
    st.subheader("Interactive Network Graph")
    
    col_filters, col_viz = st.columns([1, 3])
    
    with col_filters:
        st.write("### Filters")
        min_weight = st.slider("Min Co-occurrence Weight", 0, 50, 10, help="Filter out weak connections")
        node_limit = st.slider("Max Nodes to Show", 10, 100, 50, help="Limit graph size for clarity")
        layout_type = st.selectbox("Layout Type", ["Spring", "Circular", "Shell"])

    with col_viz:
        # Create subgraph for visualization with limits
        G = gm.graph
        
        # 1. Edge Filter
        filtered_edges = [(u, v) for u, v, d in G.edges(data=True) if d['weight'] >= min_weight]
        temp_graph = G.edge_subgraph(filtered_edges)
        
        # 2. Node Limit (Keep most connected nodes)
        if temp_graph.number_of_nodes() > node_limit:
            degrees = dict(temp_graph.degree())
            top_nodes = sorted(degrees, key=degrees.get, reverse=True)[:node_limit]
            subgraph = temp_graph.subgraph(top_nodes)
            st.caption(f"Showing top {node_limit} most connected items.")
        else:
            subgraph = temp_graph
        
        if subgraph.number_of_edges() > 0:
            fig, ax = plt.subplots(figsize=(10, 8))
            
            # Layout options
            if layout_type == "Spring":
                pos = nx.spring_layout(subgraph, k=0.15, seed=42, iterations=50)
            elif layout_type == "Circular":
                pos = nx.circular_layout(subgraph)
            elif layout_type == "Shell":
                pos = nx.shell_layout(subgraph)
            
            # Draw
            weights = [subgraph[u][v]['weight'] * 0.1 for u, v in subgraph.edges()]
            
            nx.draw_networkx_nodes(subgraph, pos, node_size=500, node_color='skyblue', alpha=0.9)
            nx.draw_networkx_edges(subgraph, pos, width=weights, edge_color='gray', alpha=0.5)
            nx.draw_networkx_labels(subgraph, pos, font_size=8, font_weight='bold')
            
            plt.axis('off')
            st.pyplot(fig)
        else:
            st.warning("No associations found with these settings. Try lowering the minimum weight.")

with tab3:
    st.header("About This Project")
    st.markdown("""
    ### Supermarket Dataset Analysis
    This project identifies purchasing patterns in a supermarket dataset using Graph Theory.
    
    #### Tech Stack
    - **Language**: Python
    - **Data Structure**: `NetworkX` Graph
    - **Analysis**: `Pandas` for data ingestion
    - **Visualization**: `Streamlit` & `Matplotlib`
    - **API**: `Flask`
    
    #### Algorithms & Data Structures
    1. **Graph Representation**: 
       - **Nodes**: Products (Milk, Bread, etc.)
       - **Edges**: Represent a co-purchase.
       - **Weights**: Frequency of co-purchase.
    
    2. **Algorithms**:
       - **Frequent Pair Mining**: Filters edges by weight to find strong associations.
       - **Graph Traversal (1-hop BFS)**: Used for finding immediate neighbors for recommendations.
       - **Ranking**: Sorting edge lists by weight to determine top bundles.
    """)
