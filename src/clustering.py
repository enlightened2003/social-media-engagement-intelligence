from sklearn.cluster import KMeans


def perform_clustering(df, n_clusters=3):
    """
    Performs K-Means clustering on the dataset.

    Parameters:
        df (pd.DataFrame): Feature-engineered data
        n_clusters (int): Number of clusters

    Returns:
        pd.DataFrame: Data with cluster labels
    """

    kmeans = KMeans(n_clusters=n_clusters, random_state=42)
    cluster_labels = kmeans.fit_predict(df)

    df_clustered = df.copy()
    df_clustered["cluster"] = cluster_labels

    return df_clustered
