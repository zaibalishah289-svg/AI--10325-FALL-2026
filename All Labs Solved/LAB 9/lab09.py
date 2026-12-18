import numpy as np
import pandas as pd
from sklearn.datasets import load_wine
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import GridSearchCV, cross_val_score, train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier


# ============================================================
# PART A — Dataset Preparation (Tasks 1 & 2)
# ============================================================
def load_and_prepare_data(test_size: float = 0.30, random_state: int = 42):
    wine = load_wine()
    df = pd.DataFrame(wine.data, columns=wine.feature_names)
    df["target"] = wine.target

    print("=== PART A: Dataset Preparation ===")
    print("First 5 rows:")
    print(df.head())
    print(f"\nDataFrame shape: {df.shape}")

    X = df.drop(columns=["target"])
    y = df["target"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=test_size,
        random_state=random_state,
        stratify=y,
    )
    print(f"Train shape: {X_train.shape}, Test shape: {X_test.shape}")
    return wine, df, X, y, X_train, X_test, y_train, y_test


# ============================================================
# PART B — Baseline Model (Task 3)
# ============================================================
def run_baseline(X_train, X_test, y_train, y_test) -> float:
    baseline_model = LogisticRegression(max_iter=5000, random_state=42)
    baseline_model.fit(X_train, y_train)
    preds = baseline_model.predict(X_test)
    baseline_acc = accuracy_score(y_test, preds)

    print("\n=== PART B: Baseline Model ===")
    print(f"Baseline Logistic Regression Accuracy (30% test split): {baseline_acc:.4f}")
    return baseline_acc


# ============================================================
# PART C — Cross-Validation (Tasks 4 & 5)
# ============================================================
def run_cross_validation(X, y, baseline_acc: float) -> float:
    lr_cv_model = LogisticRegression(max_iter=5000, random_state=42)
    cv_scores = cross_val_score(lr_cv_model, X, y, cv=5, scoring="accuracy")
    cv_mean = cv_scores.mean()

    print("\n=== PART C: 5-Fold Cross-Validation ===")
    print(f"Fold scores: {np.round(cv_scores, 4)}")
    print(f"Mean CV accuracy: {cv_mean:.4f} (std: {cv_scores.std():.4f})")
    diff = cv_mean - baseline_acc
    print(f"Comparison vs Baseline ({baseline_acc:.4f}): difference = {diff:+.4f}")
    print("Note: CV averages across 5 folds, making it less sensitive to a single split.")
    return cv_mean


# ============================================================
# PART D — Hyperparameter Tuning (Tasks 6 & 7)
# ============================================================
def run_hyperparameter_tuning(X_train, y_train):
    print("\n=== PART D: Hyperparameter Tuning (KNN) ===")

    # Task 6: Manual tuning on scaled pipeline vs raw KNN
    k_values = [3, 5, 7, 9]
    manual_scores = {}
    for k in k_values:
        model = KNeighborsClassifier(n_neighbors=k)
        score = cross_val_score(model, X_train, y_train, cv=5, scoring="accuracy").mean()
        manual_scores[k] = score
        print(f"  Manual KNN (unscaled, k={k}): 5-fold CV accuracy = {score:.4f}")

    best_manual_k = max(manual_scores, key=manual_scores.get)
    print(f"  Best manual k: {best_manual_k} ({manual_scores[best_manual_k]:.4f})")

    # Task 7: GridSearchCV on KNN
    param_grid = {"n_neighbors": [1, 3, 5, 7, 9, 11, 13, 15]}
    grid_search = GridSearchCV(
        KNeighborsClassifier(),
        param_grid=param_grid,
        cv=5,
        scoring="accuracy",
    )
    grid_search.fit(X_train, y_train)
    print(f"  GridSearchCV best params (unscaled): {grid_search.best_params_}")
    print(f"  GridSearchCV best CV score:          {grid_search.best_score_:.4f}")
    return grid_search.best_params_["n_neighbors"]


# ============================================================
# PART E — Model Comparison (Task 8)
# ============================================================
def compare_models(X, y, best_k: int) -> dict[str, float]:
    models = {
        "Logistic Regression": LogisticRegression(max_iter=5000, random_state=42),
        f"KNN (tuned, k={best_k})": KNeighborsClassifier(n_neighbors=best_k),
        "Decision Tree": DecisionTreeClassifier(random_state=42),
    }

    results = {}
    print("\n=== PART E: Model Comparison (5-Fold CV) ===")
    for name, model in models.items():
        score = cross_val_score(model, X, y, cv=5, scoring="accuracy").mean()
        results[name] = score
        print(f"  {name}: {score:.4f}")
    return results


# ============================================================
# PART F — Final Model Selection & Analysis (Tasks 9 & 10)
# ============================================================
def select_and_evaluate_best(results: dict[str, float], best_k: int, X_train, X_test, y_train, y_test):
    best_name = max(results, key=results.get)

    model_map = {
        "Logistic Regression": LogisticRegression(max_iter=5000, random_state=42),
        f"KNN (tuned, k={best_k})": KNeighborsClassifier(n_neighbors=best_k),
        "Decision Tree": DecisionTreeClassifier(random_state=42),
    }
    best_model = model_map[best_name]
    best_model.fit(X_train, y_train)
    test_acc = accuracy_score(y_test, best_model.predict(X_test))

    print("\n=== PART F: Final Model Selection ===")
    print(f"Selected best model (by 5-fold CV): {best_name} ({results[best_name]:.4f})")
    print(f"Test set accuracy on full training fit: {test_acc:.4f}")
    return best_name, test_acc


# ============================================================
# BONUS — Feature Scaling Comparison (StandardScaler)
# ============================================================
def run_bonus_scaling(X, y, best_k: int):
    print("\n=== BONUS: StandardScaler Before vs After (5-Fold CV) ===")
    pairs = [
        (
            "Logistic Regression",
            LogisticRegression(max_iter=5000, random_state=42),
            make_pipeline(StandardScaler(), LogisticRegression(max_iter=5000, random_state=42)),
        ),
        (
            f"KNN (k={best_k})",
            KNeighborsClassifier(n_neighbors=best_k),
            make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=best_k)),
        ),
    ]
    for name, unscaled, scaled in pairs:
        raw_acc = cross_val_score(unscaled, X, y, cv=5, scoring="accuracy").mean()
        scaled_acc = cross_val_score(scaled, X, y, cv=5, scoring="accuracy").mean()
        print(f"  {name}: unscaled = {raw_acc:.4f} | scaled = {scaled_acc:.4f} ({scaled_acc - raw_acc:+.4f})")


if __name__ == "__main__":
    wine, df, X, y, X_train, X_test, y_train, y_test = load_and_prepare_data(
        test_size=0.30, random_state=42
    )
    baseline_acc = run_baseline(X_train, X_test, y_train, y_test)
    run_cross_validation(X, y, baseline_acc)
    best_k = run_hyperparameter_tuning(X_train, y_train)
    results = compare_models(X, y, best_k)
    select_and_evaluate_best(results, best_k, X_train, X_test, y_train, y_test)
    run_bonus_scaling(X, y, best_k)
