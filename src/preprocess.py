def preprocess_data(df):

    df = df.dropna()

    df["goal_difference"] = df["home_goals"] - df["away_goals"]

    df["result"] = df["goal_difference"].apply(
        lambda x: 1 if x > 0 else (0 if x == 0 else -1)
    )

    return df