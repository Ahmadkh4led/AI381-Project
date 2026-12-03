import pandas as pd
import joblib
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

data = pd.read_csv("data/student-por.csv", sep=";")

FEATURES = [
    "studytime",
    "failures",
    "absences",
    "Medu",
    "Fedu",
    "traveltime",
    "goout",
    "health",
    "freetime"
]

X = data[FEATURES]
y = data["G3"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("MAE:", mean_absolute_error(y_test, predictions))
print("R2:", r2_score(y_test, predictions))

Path("models").mkdir(exist_ok=True)
joblib.dump(model, "models/model.joblib")