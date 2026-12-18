import pandas as pd
from sklearn.datasets import load_wine


def load_and_preprocess_data():
    """Load the Wine dataset, build a DataFrame, and return features X, target y, and target names."""
    wine = load_wine()
    df = pd.DataFrame(wine.data, columns=wine.feature_names)
    df["target"] = wine.target

    X = df.drop(columns=["target"])
    y = df["target"]
    return X, y, wine.target_names, df
