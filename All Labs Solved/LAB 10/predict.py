from pathlib import Path
import joblib
import numpy as np


def save_model(model, path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, path)
    return path


def load_model(path: Path):
    return joblib.load(path)


def predict_single_sample(model, sample, target_names=None):
    arr = np.asarray(sample, dtype=float).reshape(1, -1)
    pred_class = int(model.predict(arr)[0])
    pred_label = target_names[pred_class] if target_names is not None else str(pred_class)
    return pred_class, pred_label
