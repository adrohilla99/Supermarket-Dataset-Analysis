from flask import Flask, jsonify, request
import sys
import os

# Add project root to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.graph_manager import GraphManager
from src.utils import load_transactions

app = Flask(__name__)
gm = GraphManager()

# Load data on startup
csv_path = "Supermarket_dataset_PAI.csv"
if os.path.exists(csv_path):
    transactions = load_transactions(csv_path)
    for t in transactions:
        gm.add_transaction(t)

@app.route('/')
def index():
    return jsonify({"status": "running"})

@app.route('/recommendations', methods=['GET'])
def recommendations():
    item = request.args.get('item')
    if not item:
        return jsonify({"error": "Item parameter is required"}), 400
    
    recs = gm.get_recommendations(item)
    return jsonify(recs)

@app.route('/top_bundles', methods=['GET'])
def top_bundles():
    bundles = gm.get_top_bundles()
    # Bundles is list of ((item1, item2), weight)
    # Convert to JSON friendly format
    result = [{"items": list(b[0]), "weight": b[1]} for b in bundles]
    return jsonify(result)
