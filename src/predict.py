import joblib
import pandas as pd

model = joblib.load("models/match_model.pkl")


def predict_match(home_goals, away_goals):

    data = pd.DataFrame(
        [[home_goals, away_goals]],
        columns=["home_goals", "away_goals"]
    )

    prediction = model.predict(data)[0]

    if prediction == 1:
        return "Home Team Win"

    elif prediction == 0:
        return "Draw"

    else:
        return "Away Team Win"