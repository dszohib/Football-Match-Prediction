import sqlite3
import pandas as pd


def load_data():

    conn = sqlite3.connect("data/database.sqlite")

    query = """
    SELECT
        date,
        home_team_goal,
        away_team_goal
    FROM Match
    """

    df = pd.read_sql_query(query, conn)

    conn.close()

    df.rename(columns={
        "home_team_goal": "home_goals",
        "away_team_goal": "away_goals"
    }, inplace=True)

    return df