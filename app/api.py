from flask import Flask, jsonify, request
from src.graph_manager import GraphManager
from src.utils import load_transactions
import os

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
