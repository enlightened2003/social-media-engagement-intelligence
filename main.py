from src.data_loader import load_engagement_data
from src.preprocessing import preprocess_data
from src.feature_engineering import engineer_features
from src.clustering import perform_clustering
from src.insights import generate_cluster_insights

DATA_PATH = "data/raw/instagram_engagement_data.csv.gz"

df = load_engagement_data(DATA_PATH)
processed_df = preprocess_data(df)
featured_df = engineer_features(processed_df)
clustered_df = perform_clustering(featured_df, n_clusters=3)

insights_df = generate_cluster_insights(clustered_df)

print("\nCluster Insights:")
print(insights_df)


