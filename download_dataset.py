import os
import pandas as pd
from ucimlrepo import fetch_ucirepo

print("Downloading phishing dataset...")

# Fetch dataset from UCI
dataset = fetch_ucirepo(id=967)

features = dataset.data.features
targets = dataset.data.targets

# Combine features and target
df = pd.concat([features, targets], axis=1)

print("Available columns:", list(df.columns))

# Locate URL and label columns
url_col = next(
    (c for c in df.columns if str(c).lower() == "url"),
    None
)

label_col = next(
    (c for c in df.columns if str(c).lower() == "label"),
    None
)

if url_col is None or label_col is None:
    raise ValueError("URL or Label column not found.")

# Keep required columns
df = df[[url_col, label_col]].copy()
df.columns = ["url", "label"]

df = df.dropna()
df["url"] = df["url"].astype(str).str.strip()
df = df[df["url"] != ""]

# Create data folder
os.makedirs("data", exist_ok=True)

# Save dataset
df.to_csv("data/phishing_dataset.csv", index=False)

print("\nDataset downloaded successfully!")
print("Total records:", len(df))
print("\nLabel distribution:")
print(df["label"].value_counts())

print("\nDataset saved successfully!") 