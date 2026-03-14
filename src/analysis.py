def compute_metrics(df):

    metrics = {}

    metrics["total_tasks"] = len(df)

    metrics["languages"] = df["language"].nunique()

    metrics["categories"] = df["category"].nunique()

    metrics["repositories"] = df["repository_url"].nunique()

    metrics["avg_prompt_length"] = int(df["prompt_length"].mean())

    return metrics