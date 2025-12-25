import pandas as pd


def engineer_features(processed_df):
    """
    Creates behavioral features from preprocessed engagement data.

    Engineered Features:
    - engagement_score
    - activity_intensity
    - commitment_level

    Returns:
        pd.DataFrame: Dataset with engineered features
    """

    df = processed_df.copy()

    # 1️⃣ Engagement Score
    # Combines likes, comments, and story views
    df["engagement_score"] = (
        df["likes"] * 0.4 +
        df["comments"] * 0.4 +
        df["story_views"] * 0.2
    )

    # 2️⃣ Activity Intensity
    # Frequency + recency based activity
    df["activity_intensity"] = (
        df["interaction_frequency"] -
        df["last_interaction_days"]
    )

    # 3️⃣ Commitment Level
    # Long-term engagement indicator
    df["commitment_level"] = df["engagement_duration_days"]

    return df
