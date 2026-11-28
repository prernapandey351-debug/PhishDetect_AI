import os
import sys
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from features import FEATURE_NAMES, extract_features


print("\n================================")
print("       PHISHDETECT AI")
print("================================")

# Step 1: Load dataset
dataset_path = os.path.join("data", "phishing_dataset.csv")

if not os.path.exists(dataset_path):
    raise FileNotFoundError(
        "Dataset not found: " + dataset_path
    )

df = pd.read_csv(dataset_path)

df.columns = df.columns.str.strip().str.lower()

if not {"url", "label"}.issubset(df.columns):
    raise ValueError(
        "Dataset must contain url and label columns."
    )

df = df.dropna(subset=["url", "label"])
df["url"] = df["url"].astype(str).str.strip()
df["label"] = pd.to_numeric(df["label"], errors="coerce")
df = df.dropna(subset=["label"])
df = df[df["url"] != ""]

df["label"] = df["label"].astype(int)

if not set(df["label"].unique()).issubset({0, 1}):
    raise ValueError("Labels must contain only 0 and 1.")

if df["label"].nunique() != 2:
    raise ValueError("Dataset must contain both classes.")

print("\nDataset loaded successfully!")
print("Total URLs:", len(df))
print("\nLabel distribution:")
print(df["label"].value_counts().sort_index())

# Step 2: Extract URL features
print("\nExtracting URL features...")

feature_rows = []

for i, url in enumerate(df["url"]):
    result = extract_features(url)

    if isinstance(result, dict):
        row = [result[name] for name in FEATURE_NAMES]
    else:
        row = list(result)

    if len(row) != len(FEATURE_NAMES):
        raise ValueError(
            "Feature count mismatch at row " + str(i)
        )

    feature_rows.append(row)

    if (i + 1) % 20000 == 0:
        print("Processed:", i + 1, "URLs")

X = pd.DataFrame(
    feature_rows,
    columns=FEATURE_NAMES
)

X = X.apply(pd.to_numeric, errors="coerce")
X = X.replace([float("inf"), float("-inf")], 0)
X = X.fillna(0)

y = df["label"]

print("\nFeature extraction completed!")
print("Number of features:", len(FEATURE_NAMES))

# Step 3: Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining records:", len(X_train))
print("Testing records:", len(X_test))

# Step 4: Train Random Forest
print("\nTraining Random Forest AI Model...")

model = RandomForestClassifier(
    n_estimators=100,
    max_depth=20,
    random_state=42,
    n_jobs=-1,
    class_weight="balanced"
)

model.fit(X_train, y_train)

print("\nModel training completed!")

# Step 5: Evaluate model
predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("\n================================")
print("       MODEL EVALUATION")
print("================================")

print(f"\nModel Accuracy: {accuracy * 100:.2f}%")

print("\nClassification Report:")
print(
    classification_report(
        y_test,
        predictions,
        labels=[0, 1],
        target_names=["Phishing", "Legitimate"],
        zero_division=0
    )
)

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))

# Step 6: Save trained model
joblib.dump(
    {
        "model": model,
        "feature_names": FEATURE_NAMES,
        "accuracy": accuracy
    },
    "phishdetect_model.joblib"
)

print("\n================================")
print("MODEL SAVED SUCCESSFULLY!")
print("File: phishdetect_model.joblib")
print("================================")