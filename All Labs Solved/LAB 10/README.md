# AI-216 Lab 10 — End-to-End AI Project Implementation

## Project Structure
- `preprocessing.py` — Loads scikit-learn's **Wine** dataset (`(178, 14)` DataFrame) and returns `X`, `y`, and class names.
- `train.py` — Performs stratified train/test splitting and trains `LogisticRegression`, `KNN`, or `DecisionTree` (with optional `StandardScaler`).
- `evaluate.py` — Computes accuracy, confusion matrix, and classification report, and writes `artifacts/evaluation_report.txt`.
- `predict.py` — Saves/loads `artifacts/wine_model.joblib` via `joblib` and predicts on a single sample.
- `main.py` — Runs the full pipeline, reloads the saved model, tests single-sample inference, and compares scaled vs. unscaled models.
- `artifacts/` — Generated runtime outputs (`wine_model.joblib` and `evaluation_report.txt`).
- `__pycache__/` — Python import cache created automatically during execution.

## Model Used
Primary model: **StandardScaler + LogisticRegression** (compared against **KNN** and **Decision Tree** in Part F).

## Evaluation Results
- **Primary Model (`StandardScaler + LogisticRegression`):** `1.0000` test accuracy (`45/45` correct; confusion matrix `[[15, 0, 0], [0, 18, 0], [0, 0, 12]]`).
- **Single-Sample Prediction:** `predicted=0 (class_0)`, `actual=0`.
- **Scaling Comparison (Part F & Bonus):**
  - `logreg`: scaled `1.0000` vs. unscaled `0.9556`
  - `knn`: scaled `0.9333` vs. unscaled `0.7778`
  - `dt`: scaled `0.9556` vs. unscaled `0.9556`

## Improvement Suggestion
Validate incoming feature arrays against the expected 13-feature schema/names before calling `predict()` (which also removes the `UserWarning` when passing a raw NumPy row to a DataFrame-fitted scaler), and store metadata alongside the `.joblib` artifact.
