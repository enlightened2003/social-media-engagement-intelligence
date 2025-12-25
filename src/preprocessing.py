import pandas as pd
from sklearn.preprocessing import StandardScaler


def preprocess_data(df):
    """
    Cleans and preprocesses engagement data.

    Steps:
    - Handle missing values
    - Scale numerical features

    Returns:
        pd.DataFrame: Preprocessed data
    """

    # Drop user_id for ML processing (keep it separately if needed)
    features = df.drop(columns=["user_id"])

    # Handle missing values (if any)
    features = features.fillna(features.mean())

    # Standardize numerical features
    scaler = StandardScaler()
    scaled_data = scaler.fit_transform(features)

    processed_df = pd.DataFrame(
        scaled_data,
        columns=features.columns
    )

    return processed_df
