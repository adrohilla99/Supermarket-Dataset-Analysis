import pandas as pd

def load_transactions(file_path):
    """
    Load transactions from a CSV file.
    Groups items by Member_number and Date to form a transaction.
    
    Args:
        file_path (str): Path to the CSV file.
        
    Returns:
        list: A list of lists, where each sublist contains item descriptions for a transaction.
    """
    try:
        df = pd.read_csv(file_path)
        # Group by Member_number and Date
        transactions_df = df.groupby(['Member_number', 'Date'])['itemDescription'].apply(list)
        return transactions_df.tolist()
    except FileNotFoundError:
        print(f"Error: File not found at {file_path}")
        return []
    except Exception as e:
        print(f"An error occurred: {e}")
        return []
