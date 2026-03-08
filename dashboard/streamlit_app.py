import streamlit as st
import sys

sys.path.append("src")

from predict import predict_match


st.set_page_config(
    page_title="AI Football Match Predictor",
    page_icon="⚽",
    layout="wide"
)

st.title("⚽ AI Football Match Prediction System")

st.markdown(
"""
This AI system predicts football match outcomes using machine learning
trained on historical European football match data.
"""
)

st.sidebar.header("Match Inputs")

home_goals = st.sidebar.slider(
    "Expected Home Goals",
    0, 5, 1
)

away_goals = st.sidebar.slider(
    "Expected Away Goals",
    0, 5, 1
)

predict_button = st.sidebar.button("Predict Match Outcome")


if predict_button:

    result = predict_match(home_goals, away_goals)

    st.subheader("Prediction")

    st.success(result)

else:

    st.info("Adjust match parameters from the sidebar and click Predict.")