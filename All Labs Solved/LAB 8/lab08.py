import numpy as np
import pandas as pd
from sklearn.datasets import load_wine
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
)
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier


# ============================================================
# PART A — Dataset Preparation (Tasks 1, 2, 3)
# ============================================================
def load_and_prepare_data(test_size: float = 0.25, random_state: int = 42):
    wine = load_wine()
    df = pd.DataFrame(wine.data, columns=wine.feature_names)
    df["target"] = wine.target

    print("=== PART A: Dataset Preparation ===")
    print("First 5 rows:")
    print(df.head())
    print(f"\nDataFrame shape: {df.shape}")
    print("\nTarget class distribution:")
    print(df["target"].value_counts().sort_index())

    X = df.drop(columns=["target"])
    y = df["target"]
    print(f"\nX shape: {X.shape}, y shape: {y.shape}")

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=test_size,
        random_state=random_state,
        stratify=y,
    )
    print(f"Train split: {X_train.shape}, Test split: {X_test.shape}")
    return wine, df, X_train, X_test, y_train, y_test


# ============================================================
# PART B — Model Training (Tasks 3 & 4 in lab numbering)
# ============================================================
def train_models(X_train, y_train, X_test, k: int = 5):
    lr_model = make_pipeline(
        StandardScaler(),
        LogisticRegression(max_iter=1000, random_state=42),
    )
    knn_model = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=k))

    lr_model.fit(X_train, y_train)
    knn_model.fit(X_train, y_train)

    lr_preds = lr_model.predict(X_test)
    knn_preds = knn_model.predict(X_test)

    agreement = np.mean(lr_preds == knn_preds) * 100
    print("\n=== PART B: Model Training ===")
    print(f"Prediction agreement (Logistic Regression vs KNN k={k}): {agreement:.2f}%")
    return lr_model, knn_model, lr_preds, knn_preds


# ============================================================
# PART C — Model Evaluation (Tasks 5, 6, 7)
# ============================================================
def evaluate_models(y_test, lr_preds, knn_preds, target_names):
    lr_acc = accuracy_score(y_test, lr_preds)
    knn_acc = accuracy_score(y_test, knn_preds)

    print("\n=== PART C: Model Evaluation ===")
    print(f"Logistic Regression Accuracy: {lr_acc:.4f}")
    print(f"KNN Accuracy:                 {knn_acc:.4f}")
    better = "Logistic Regression" if lr_acc >= knn_acc else "KNN"
    print(f"Better model on test set:     {better}")

    cm = confusion_matrix(y_test, lr_preds)
    print("\nConfusion Matrix (Logistic Regression):")
    print(cm)

    # Multi-class (0, 1, 2) TP/FP/FN/TN per class summary
    total = cm.sum()
    for idx, label in enumerate(target_names):
        tp = cm[idx, idx]
        fp = cm[:, idx].sum() - tp
        fn = cm[idx, :].sum() - tp
        tn = total - (tp + fp + fn)
        print(f"  Class {idx} ({label}) -> TP={tp}, FP={fp}, FN={fn}, TN={tn}")

    print("\nClassification Report (Logistic Regression):")
    print(classification_report(y_test, lr_preds, target_names=target_names, digits=4))
    return lr_acc, knn_acc


# ============================================================
# PART D — Model Improvement (Tasks 8 & 9)
# ============================================================
def run_experiments(df: pd.DataFrame):
    print("\n=== PART D: Feature & Split Experiments ===")
    y = df["target"]

    # Task 8: 1 feature vs 2 features (adapted to Wine columns)
    for cols, label in [
        (["alcohol"], "1 feature (alcohol)"),
        (["alcohol", "malic_acid"], "2 features (alcohol + malic_acid)"),
    ]:
        X_train, X_test, y_train, y_test = train_test_split(
            df[cols], y, test_size=0.25, random_state=42, stratify=y
        )
        clf = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
        clf.fit(X_train, y_train)
        acc = accuracy_score(y_test, clf.predict(X_test))
        print(f"  {label}: accuracy = {acc:.4f}")

    # Task 9: test_size = 0.5
    X_all = df.drop(columns=["target"])
    X_train, X_test, y_train, y_test = train_test_split(
        X_all, y, test_size=0.5, random_state=42, stratify=y
    )
    clf = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
    clf.fit(X_train, y_train)
    acc_50 = accuracy_score(y_test, clf.predict(X_test))
    print(f"  Full features with test_size=0.5: accuracy = {acc_50:.4f}")


# ============================================================
# PART E — Mini ML Pipeline (End-to-End)
# ============================================================
def run_mini_pipeline():
    wine = load_wine()
    X_train, X_test, y_train, y_test = train_test_split(
        wine.data,
        wine.target,
        test_size=0.25,
        random_state=42,
        stratify=wine.target,
    )
    model = make_pipeline(
        StandardScaler(),
        LogisticRegression(max_iter=1000, random_state=42),
    )
    model.fit(X_train, y_train)
    preds = model.predict(X_test)

    print("\n=== PART E: Mini ML Pipeline ===")
    print("Model used:        StandardScaler + LogisticRegression")
    print(f"Accuracy score:    {accuracy_score(y_test, preds):.4f}")
    print("Confusion matrix:")
    print(confusion_matrix(y_test, preds))


# ============================================================
# BONUS — Decision Tree Comparison
# ============================================================
def run_bonus_comparison(X_train, y_train, X_test, y_test, lr_acc, knn_acc):
    dt_model = DecisionTreeClassifier(random_state=42)
    dt_model.fit(X_train, y_train)
    dt_preds = dt_model.predict(X_test)
    dt_acc = accuracy_score(y_test, dt_preds)

    scores = {
        "Logistic Regression": lr_acc,
        "KNN (k=5)": knn_acc,
        "Decision Tree": dt_acc,
    }
    best_model = max(scores, key=scores.get)

    print("\n=== BONUS: 3-Model Comparison ===")
    for name, score in scores.items():
        print(f"  {name}: {score:.4f}")
    print(f"Best model: {best_model}")


if __name__ == "__main__":
    wine, df, X_train, X_test, y_train, y_test = load_and_prepare_data(
        test_size=0.25, random_state=42
    )
    lr_model, knn_model, lr_preds, knn_preds = train_models(
        X_train, y_train, X_test, k=5
    )
    lr_acc, knn_acc = evaluate_models(
        y_test, lr_preds, knn_preds, wine.target_names
    )
    run_experiments(df)
    run_mini_pipeline()
    run_bonus_comparison(X_train, y_train, X_test, y_test, lr_acc, knn_acc)
