from pathlib import Path
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


def evaluate_model(model, X_test, y_test, target_names, report_path: Path | None = None):
    """Evaluate a trained model and optionally save a text report."""
    preds = model.predict(X_test)
    acc = accuracy_score(y_test, preds)
    cm = confusion_matrix(y_test, preds)
    report = classification_report(y_test, preds, target_names=target_names, digits=4)

    summary = (
        f"Accuracy: {acc:.4f}\n"
        f"Confusion Matrix:\n{cm}\n\n"
        f"Classification Report:\n{report}"
    )
    print(summary)

    if report_path is not None:
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text(summary, encoding="utf-8")

    return acc, cm, report
