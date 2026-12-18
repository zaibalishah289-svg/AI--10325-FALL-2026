from pathlib import Path
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

from evaluate import evaluate_model
from predict import load_model, predict_single_sample, save_model
from preprocessing import load_and_preprocess_data
from train import build_model, train_model


def main():
    base_dir = Path(__file__).resolve().parent
    artifacts_dir = base_dir / "artifacts"
    model_path = artifacts_dir / "wine_model.joblib"
    report_path = artifacts_dir / "evaluation_report.txt"

    # 1. Preprocess
    X, y, target_names, df = load_and_preprocess_data()
    print(f"Loaded Wine dataset: shape={df.shape}, classes={list(target_names)}")

    # 2. Train primary model (Logistic Regression with StandardScaler)
    model, X_test, y_test = train_model(X, y, model_name="logreg", use_scaler=True)

    # 3. Evaluate & save report (Bonus)
    print("\n=== Primary Model Evaluation (LogReg + StandardScaler) ===")
    acc, _, _ = evaluate_model(model, X_test, y_test, target_names, report_path=report_path)

    # 4. Save & reload model, then predict one sample
    save_model(model, model_path)
    loaded_model = load_model(model_path)
    sample_class, sample_label = predict_single_sample(loaded_model, X_test.iloc[0].values, target_names)
    actual_class = int(y_test.iloc[0])
    print(f"\nSingle-sample prediction: predicted={sample_class} ({sample_label}), actual={actual_class}")

    # 5. Part F — Experimentation (compare models) & Bonus scaling check
    X_tr, X_te, y_tr, y_te = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )
    print("\n=== Part F & Bonus: Model & Scaling Comparison ===")
    for name in ("logreg", "knn", "dt"):
        scaled_clf = build_model(name, use_scaler=True).fit(X_tr, y_tr)
        raw_clf = build_model(name, use_scaler=False).fit(X_tr, y_tr)
        s_acc = accuracy_score(y_te, scaled_clf.predict(X_te))
        r_acc = accuracy_score(y_te, raw_clf.predict(X_te))
        print(f"  {name:6s} -> scaled: {s_acc:.4f} | unscaled: {r_acc:.4f}")


if __name__ == "__main__":
    main()
