# AI-216 Lab 09 — Model Tuning & Cross-Validation

## Overview
Evaluated and tuned classification models on scikit-learn's **Wine** dataset (`178` rows, `14` DataFrame columns including `target`; `124` train, `54` test with a `30%` stratified split) inside `lab09.py`[cite: 28, 29].

## Tuning Process
- **Baseline:** Logistic Regression on the `30%` test split achieved `0.9630` accuracy[cite: 28, 29].
- **Cross-Validation:** 5-fold CV for Logistic Regression gave a mean accuracy of `0.9611` (`std: 0.0377`, `-0.0019` vs. baseline), providing a steadier estimate than a single split[cite: 28, 29].
- **Hyperparameter Tuning (KNN):** Manual 5-fold CV across `k` in `{3, 5, 7, 9}` peaked at `k=3` (`0.7177`), while `GridSearchCV` selected `n_neighbors=1` (`0.7180`)[cite: 28, 29].
- **Bonus Scaling:** Adding `StandardScaler` raised 5-fold CV accuracy for Logistic Regression from `0.9611` to `0.9832` (`+0.0221`) and for KNN (`k=1`) from `0.7251` to `0.9495` (`+0.2244`)[cite: 29].

## Model Comparison & Final Selection
- **Logistic Regression:** `0.9611` (5-fold CV), `0.9630` test accuracy on full training fit[cite: 29].
- **Decision Tree:** `0.8654` (5-fold CV)[cite: 29].
- **KNN (tuned, `k=1`):** `0.7251` (5-fold CV)[cite: 29].
- **Selected Model:** **Logistic Regression** was chosen as the best overall model based on its higher cross-validation and test performance[cite: 29].

## Files in Folder
- `lab09.py` — Categorized tuning, CV, comparison, selection, and scaling pipeline[cite: 28, 29].
- `README.md` — Tuning notes, model comparison, and selection reasoning[cite: 27, 28, 29].

## How to Run
```powershell
cd "LAB 9"
py lab09.py
