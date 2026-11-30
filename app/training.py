from pathlib import Path

import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, classification_report


FEATURES = ["studytime", "failures", "absences", "G1", "G2"]

BASE_DIR = Path(__file__).resolve().parents[1]


def train_model():
    df = pd.read_csv(
        BASE_DIR / "data" / "student-por.csv",
        sep=";"
    )

    X = df[FEATURES]
    y = (df["G3"] >= 10).astype(int)

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    model = Pipeline([
        ("scaler", StandardScaler()),
        ("classifier", LogisticRegression(
            max_iter=1000,
            class_weight="balanced"
        ))
    ])

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    print("Accuracy:", accuracy_score(y_test, predictions))
    print(classification_report(y_test, predictions))

    model_path = BASE_DIR / "models" / "model.joblib"
    model_path.parent.mkdir(parents=True, exist_ok=True)

    joblib.dump(model, model_path)

    print("Model saved successfully!")


if __name__ == "__main__":
    train_model()
