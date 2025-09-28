import pandas as pd

def load_data(file_path='metadata.csv'):
    """
    Load the metadata CSV into a pandas DataFrame.
    
    Args:
        file_path (str): Path to the CSV file.
        
    Returns:
        pd.DataFrame: Loaded DataFrame, or None if file not found.
    """
    try:
        df = pd.read_csv(file_path)
        print("Dataset loaded successfully.")
        return df
    except FileNotFoundError:
        print(f"Error: File not found at {file_path}")
        return None

def clean_data(df):
    """
    Clean the dataset for analysis:
    - Convert publish_time to datetime
    - Drop rows with missing publish_time
    - Extract year
    - Add abstract word count column
    
    Args:
        df (pd.DataFrame): Raw dataset
        
    Returns:
        pd.DataFrame: Cleaned dataset
    """
    df = df.copy()
    
    # Convert publish_time to datetime
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    
    # Drop rows with missing dates
    df = df.dropna(subset=['publish_time'])
    
    # Extract publication year
    df['year'] = df['publish_time'].dt.year
    
    # Add abstract word count
    df['abstract_word_count'] = df['abstract'].fillna("").apply(lambda x: len(str(x).split()))
    
    print(f"Cleaned dataset shape: {df.shape}")
    return df
