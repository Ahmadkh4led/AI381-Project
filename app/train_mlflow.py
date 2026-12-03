import hashlib
import pandas as pd
import mlflow
import mlflow.sklearn

from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import (
    RandomForestRegressor,
    GradientBoostingRegressor
)
from sklearn.metrics import mean_absolute_error, r2_score
from mlflow.models import infer_signature

DATA_PATH = Path("data/student-por.csv")

data = pd.read_csv(DATA_PATH, sep=";")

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

data_hash = hashlib.sha256(
    DATA_PATH.read_bytes()
).hexdigest()

mlflow.set_tracking_uri("sqlite:///mlflow.db")
mlflow.set_experiment("Student Grade Prediction")

models = {
    "Linear Regression": LinearRegression(),
    "Random Forest": RandomForestRegressor(
        n_estimators=100,
        random_state=42
    ),
    "Gradient Boosting": GradientBoostingRegressor(
        random_state=42
    )
}

for name, model in models.items():

    with mlflow.start_run(run_name=name):

        model.fit(X_train, y_train)
        predictions = model.predict(X_test)

        mae = mean_absolute_error(y_test, predictions)
        r2 = r2_score(y_test, predictions)

        mlflow.log_params(model.get_params())
        mlflow.log_param("model_name", name)
        mlflow.log_param("data_sha256", data_hash)
        mlflow.log_param("test_size", 0.2)
        mlflow.log_param("split_seed", 42)

        mlflow.log_metric("mae", mae)
        mlflow.log_metric("r2", r2)

        signature = infer_signature(
            X_train, model.predict(X_train)
        )

        mlflow.sklearn.log_model(
            model,
            name="model",
            signature=signature,
            input_example=X_train.head(5),
            serialization_format="skops",
            skops_trusted_types=[
                "sklearn.tree._tree.Tree"
            ]
        )

        print(f"\nModel: {name}")
        print(f"MAE: {mae:.4f}")
        print(f"R2: {r2:.4f}")
        print(f"Run ID: {mlflow.active_run().info.run_id}")