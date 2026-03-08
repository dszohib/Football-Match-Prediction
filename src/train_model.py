import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

from data_loader import load_data
from preprocess import preprocess_data
from feature_engineering import create_features


df = load_data()

df = preprocess_data(df)

X, y = create_features(df)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestClassifier(n_estimators=200)

model.fit(X_train, y_train)

joblib.dump(model, "models/match_model.pkl")

print("Model trained successfully.")