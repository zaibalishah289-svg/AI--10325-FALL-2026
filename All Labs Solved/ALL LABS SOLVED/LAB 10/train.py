from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier


def build_model(model_name: str = "logreg", use_scaler: bool = True):
    name = model_name.lower()
    if name == "logreg":
        estimator = LogisticRegression(max_iter=5000, random_state=42)
    elif name == "knn":
        estimator = KNeighborsClassifier(n_neighbors=5)
    elif name == "dt":
        estimator = DecisionTreeClassifier(random_state=42)
    else:
        raise ValueError(f"Unsupported model_name: {model_name}")

    if use_scaler:
        return make_pipeline(StandardScaler(), estimator)
    return estimator


def train_model(
    X,
    y,
    model_name: str = "logreg",
    use_scaler: bool = True,
    test_size: float = 0.25,
    random_state: int = 42,
):
    """Split X and y, train the selected classifier, and return model, X_test, and y_test."""
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=test_size,
        random_state=random_state,
        stratify=y,
    )
    model = build_model(model_name=model_name, use_scaler=use_scaler)
    model.fit(X_train, y_train)
    return model, X_test, y_test
