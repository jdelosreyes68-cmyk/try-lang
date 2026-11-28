import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score

def run_kmeans(df, feature_columns, k=3, random_state=42):
    """Run K-Means only on user-selected columns from the uploaded survey."""
    if not feature_columns:
        raise ValueError("Select at least one feature column.")
    data = df[feature_columns].copy()
    numeric = data.select_dtypes(include="number").columns.tolist()
    categorical = [c for c in data.columns if c not in numeric]
    transformers = []
    if numeric:
        transformers.append(("num", Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("scale", StandardScaler())
        ]), numeric))
    if categorical:
        transformers.append(("cat", Pipeline([
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("encode", OneHotEncoder(handle_unknown="ignore", sparse_output=False))
        ]), categorical))
    prep = ColumnTransformer(transformers)
    matrix = prep.fit_transform(data)
    if len(data) <= k:
        raise ValueError("The number of rows must be greater than k.")
    labels = KMeans(n_clusters=k, random_state=random_state, n_init=10).fit_predict(matrix)
    score = silhouette_score(matrix, labels) if len(set(labels)) > 1 else None
    return labels, score

def compare_classifiers(df, feature_columns, target_column, random_state=42):
    """Exploratory classification; user must choose a target and predictors."""
    if not feature_columns:
        raise ValueError("Select at least one predictor.")
    data = df[feature_columns + [target_column]].dropna()
    if data[target_column].nunique() < 2:
        raise ValueError("The target must contain at least two classes.")
    y = LabelEncoder().fit_transform(data[target_column].astype(str))
    X = pd.get_dummies(data[feature_columns], dummy_na=True)
    stratify = y if pd.Series(y).value_counts().min() >= 2 else None
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=.25, random_state=random_state, stratify=stratify)
    models = {
        "Decision Tree": DecisionTreeClassifier(max_depth=6, min_samples_leaf=3,
                                                class_weight="balanced", random_state=random_state),
        "Random Forest": RandomForestClassifier(n_estimators=250, min_samples_leaf=2,
                                                class_weight="balanced", random_state=random_state),
        "Naive Bayes": GaussianNB()
    }
    rows = []
    for name, model in models.items():
        model.fit(X_train, y_train)
        pred = model.predict(X_test)
        rows.append({"Model": name,
                     "Accuracy": accuracy_score(y_test, pred),
                     "Precision": precision_score(y_test, pred, average="weighted", zero_division=0),
                     "Recall": recall_score(y_test, pred, average="weighted", zero_division=0),
                     "F1-score": f1_score(y_test, pred, average="weighted", zero_division=0)})
    return pd.DataFrame(rows)
