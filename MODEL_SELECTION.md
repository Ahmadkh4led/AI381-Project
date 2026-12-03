# Model Selection

## Objective

Predict the final student grade (G3) on a scale of 0 to 20 using student-related features, excluding G1 and G2.

## Dataset

- Dataset: student-por.csv
- Training set: 80%
- Test set: 20%
- Random seed: 42

## Model Comparison

| Model             | MAE    | R2     |
|-------------------|--------|--------|
| Linear Regression | 2.1262 | 0.1703 |
| Random Forest     | 2.2130 | 0.0830 |
| Gradient Boosting | 2.3296 | 0.0180 |

## Selected Champion

- Model: Linear Regression
- Registered model: student-grade-model
- Version: 1
- Alias: champion
- Run ID: 8280d3f1cb504b919f4c799643d268cd0

Linear Regression was selected because it achieved the lowest MAE and the highest R2 among the evaluated models.

## MLflow Tracking

All three models were tracked using MLflow, including:

- Model parameters
- Evaluation metrics
- Dataset SHA-256 hash
- Model signature
- Input examples
- Model artifacts

## Promotion Gate

The minimum required MAE improvement is 0.02.

- First execution: Promotion successful.


## Testing

All 10 automated API tests passed after promoting the champion model locally.

## Limitations

The selected model has limited predictive power, with an R2 of 0.1703. Further improvements should use validation data for model selection and an independent test set for final evaluation.
