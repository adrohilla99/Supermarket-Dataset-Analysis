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

# Main Area
col1, col2 = st.columns(2)

with col1:
    st.subheader("Top Product Bundles")
    top_n = st.slider("Number of bundles", 3, 10, 5)
    bundles = gm.get_top_bundles(n=top_n)
    for bundle, weight in bundles:
        st.write(f"- {bundle[0]} + {bundle[1]} (Freq: {weight})")

with col2:
    st.subheader("Network Visualization")
    # Filter for viz
    min_weight = st.slider("Minimum Co-occurrence Weight", 0, 50, 5)
    
    # Create subgraph for visualization
    G = gm.graph
    filtered_edges = [(u, v) for u, v, d in G.edges(data=True) if d['weight'] >= min_weight]
    subgraph = G.edge_subgraph(filtered_edges)
    
    if subgraph.number_of_edges() > 0:
        fig, ax = plt.subplots(figsize=(10, 8))
        pos = nx.spring_layout(subgraph, k=0.5, seed=42)
        nx.draw(subgraph, pos, ax=ax, with_labels=True, node_color='skyblue', 
                node_size=1000, font_size=8, edge_color='gray')
        st.pyplot(fig)
    else:
        st.warning("No associations found with this weight threshold.")

st.markdown("---")
st.info("Built with NetworkX, Streamlit and Python")
