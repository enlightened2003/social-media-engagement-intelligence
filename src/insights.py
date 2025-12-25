import pandas as pd


def generate_cluster_insights(clustered_df):
    """
    Generates business-style insights for each cluster.

    Parameters:
        clustered_df (pd.DataFrame): Data with cluster labels

    Returns:
        pd.DataFrame: Cluster-level summary with insights
    """

    # Compute mean values for each cluster
    cluster_summary = clustered_df.groupby("cluster").mean()

    insights = []

    for cluster_id, row in cluster_summary.iterrows():

        if row["engagement_score"] > 0.5 and row["activity_intensity"] > 0.5:
            label = "High Engagement Users"
            meaning = "Highly active and loyal users with strong interaction patterns."
            action = "Target for loyalty programs, early access features, and brand advocacy."

        elif row["engagement_score"] > -0.2:
            label = "Moderate Engagement Users"
            meaning = "Regular users with moderate activity and growth potential."
            action = "Use personalized recommendations and engagement nudges."

        else:
            label = "Low / Dormant Users"
            meaning = "Low activity users with weak engagement and high churn risk."
            action = "Apply re-engagement strategies such as reminders or content refresh."

        insights.append({
            "cluster": cluster_id,
            "engagement_type": label,
            "behavior_profile": meaning,
            "recommended_action": action
        })

    insights_df = pd.DataFrame(insights)

    return insights_df
