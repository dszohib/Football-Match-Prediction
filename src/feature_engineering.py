def create_features(df):

    features = df[[
        "home_goals",
        "away_goals"
    ]]

    target = df["result"]

    return features, target