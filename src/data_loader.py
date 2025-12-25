import pandas as pd
import os


def load_engagement_data(file_path):
    """
    Loads the engagement dataset from the given path.

    Parameters:
        file_path (str): Path to the dataset

    Returns:
        pd.DataFrame: Loaded dataset
    """

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Dataset not found at: {file_path}")

    df = pd.read_csv(file_path)
    return df
