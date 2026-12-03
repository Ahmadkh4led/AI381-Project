import mlflow
import joblib

from pathlib import Path
from mlflow.tracking import MlflowClient

mlflow.set_tracking_uri("sqlite:///mlflow.db")

MODEL_NAME = "student-grade-model"
MIN_GAIN = 0.02

client = MlflowClient()

runs = mlflow.search_runs(
    experiment_names=["Student Grade Prediction"],
    filter_string="attributes.status = 'FINISHED'",
    order_by=["metrics.mae ASC"]
)

if runs.empty:
    raise SystemExit("No completed training runs found.")

candidate = runs.iloc[0]

candidate_mae = float(candidate["metrics.mae"])
run_id = candidate["run_id"]

print("Candidate:", candidate["params.model_name"])
print("Candidate MAE:", candidate_mae)

champion = None

try:
    champion = client.get_model_version_by_alias(
        MODEL_NAME, "champion"
    )
except mlflow.exceptions.MlflowException as error:
    if error.error_code != "RESOURCE_DOES_NOT_EXIST":
        raise

if champion is not None:
    champion_run = client.get_run(champion.run_id)
    champion_mae = champion_run.data.metrics["mae"]

    gain = champion_mae - candidate_mae

    print("Champion MAE:", champion_mae)
    print("Improvement:", gain)

    if gain < MIN_GAIN:
        raise SystemExit(
            "Promotion blocked: insufficient improvement."
        )

model_uri = f"runs:/{run_id}/model"

model = mlflow.sklearn.load_model(model_uri)

version = mlflow.register_model(
    model_uri, MODEL_NAME
)

Path("models").mkdir(exist_ok=True)

joblib.dump(model, "models/model.joblib")

client.set_registered_model_alias(
    MODEL_NAME, "champion", version.version
)

print("Promotion successful!")
print("Champion version:", version.version)
print("Champion Run ID:", run_id)