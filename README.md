# AI Football Match Outcome Prediction

## Overview

This project builds a machine learning system that predicts football match outcomes using historical match data from European leagues.

The model predicts whether the home team will win, the match will end in a draw, or the away team will win.

The project also includes an interactive Streamlit dashboard for making predictions.

## Dataset

European Soccer Database

https://www.kaggle.com/datasets/hugomathien/soccer

The dataset contains more than 25,000 football matches from multiple European leagues.

The dataset is stored as a SQLite database.

## Project Structure

football-match-ai

data/
database.sqlite

src/
data_loader.py
preprocess.py
feature_engineering.py
train_model.py
predict.py

dashboard/
streamlit_app.py

models/

requirements.txt
README.md

## Installation

Clone the repository.

Install dependencies:

pip install -r requirements.txt

## Train the Model

python src/train_model.py

This will train the model and save it inside the models folder.

## Run the Dashboard

python -m streamlit run dashboard/streamlit_app.py

## Technologies Used

Python
Pandas
Scikit-Learn
Streamlit
SQLite

## Author

Zohib Khan
Data Science | Machine Learning | AI
# Football-Match-Prediction
