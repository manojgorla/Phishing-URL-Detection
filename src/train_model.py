import os
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib
from feature_extraction import extract_features  # if you’re using a separate file for this

# ✅ Add these lines right below your imports
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "phishing_dataset.csv")
MODEL_PATH = os.path.join(BASE_DIR, "models", "phishing_model.pkl")

def main():
    # ✅ Now use the correct path
    df = pd.read_csv(DATA_PATH)
    print("✅ Dataset loaded successfully!")

    # Split into input/output
    X_urls = df['URL']
    y = df['Result']

    # Extract features for all URLs
    feature_dicts = [extract_features(url) for url in X_urls]

    # Convert list of dicts to DataFrame for numeric training
    X = pd.DataFrame(feature_dicts)


    # Train/test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Train model
    model = RandomForestClassifier()
    model.fit(X_train, y_train)

    # Evaluate
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    print(f"✅ Accuracy: {acc:.2f}")

    # Save model
    joblib.dump(model, MODEL_PATH)
    print(f"💾 Model saved to: {MODEL_PATH}")

if __name__ == "__main__":
    main()
