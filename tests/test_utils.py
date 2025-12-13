
import pytest
import os
import pandas as pd
from src.utils import load_transactions

def test_load_transactions(tmp_path):
    # Create a dummy CSV file
    df = pd.DataFrame({
        'Member_number': [1, 1, 2, 2, 2],
        'Date': ['2023-01-01', '2023-01-01', '2023-01-02', '2023-01-02', '2023-01-03'],
        'itemDescription': ['apples', 'bananas', 'milk', 'bread', 'eggs']
    })
    # Transaction 1: 1, 2023-01-01 -> [apples, bananas]
    # Transaction 2: 2, 2023-01-02 -> [milk, bread]
    # Transaction 3: 2, 2023-01-03 -> [eggs] (Single item transaction)
    
    csv_path = tmp_path / "test_transactions.csv"
    df.to_csv(csv_path, index=False)
    
    transactions = load_transactions(str(csv_path))
    
    assert len(transactions) == 3
    
    # Sort items within transactions for comparison compatibility
    transactions = [sorted(t) for t in transactions]
    expected = [sorted(['apples', 'bananas']), sorted(['milk', 'bread']), sorted(['eggs'])]
    
    # Sort transactions by first item to ensure order matches
    transactions.sort()
    expected.sort()
    
    assert transactions == expected
