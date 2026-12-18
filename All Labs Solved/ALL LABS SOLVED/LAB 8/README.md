# AI-216 Lab 08 — Machine Learning Pipeline & Model Evaluation

## Overview
Built and evaluated an end-to-end multi-class classification workflow on scikit-learn's **Wine** dataset (`178` rows, `13` features, `3` classes: `0` = 59, `1` = 71, `2` = 48) inside `lab08.py`, using a `75/25` stratified split (`133` train, `45` test).

## Models Used
- **Logistic Regression** (with `StandardScaler` pipeline): linear classifier achieving **1.0000** test accuracy (45/45 correct, zero misclassifications).
- **K-Nearest Neighbors (KNN, `k=5`)** (with `StandardScaler` pipeline): distance-based classifier achieving **0.9333** test accuracy (`93.33%` prediction agreement with Logistic Regression).
- **Decision Tree (Bonus)**: non-linear rule-based model achieving **0.9556** test accuracy.

## Results & Observations
- **Best Model:** **Logistic Regression** performed best overall on the test split (`1.0000`), ahead of Decision Tree (`0.9556`) and KNN (`0.9333`).
- **Feature & Split Experiments:** Using only `alcohol` gave `0.6889` accuracy, adding `malic_acid` improved it to `0.8222`, and changing the split to `test_size=0.5` with all features gave `0.9551`.
- **Key Observation:** Feature scaling via `StandardScaler` keeps margin/distance models aligned on multi-scale chemical features, and more informative features materially improve separation over single-feature baselines.

## Files in Folder
- `lab08.py` — Categorized ML pipeline covering Parts A–E and the bonus 3-model comparison.
- `README.md` — Lab summary, model comparison, and observations.

## How to Run
```powershell
cd "LAB 8"
py lab08.py
