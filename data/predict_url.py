import os
import joblib
import pandas as pd

from pathlib import Path
from features import extract_features, FEATURE_NAMES


# Project folder ka path
BASE_DIR = Path(__file__).resolve().parent

# Trained model ka path
MODEL_PATH = BASE_DIR.parent / "phishdetect_model.joblib"


def load_model():

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "Trained model not found: " + str(MODEL_PATH)
        )

    saved_data = joblib.load(MODEL_PATH)

    model = saved_data["model"]

    return model


def predict_url(url):

    url = str(url).strip()

    if not url:
        raise ValueError("Please enter a URL.")

    # Load trained model
    model = load_model()

    # Extract URL features
    extracted = extract_features(url)

    # Create DataFrame with correct feature names
    features = pd.DataFrame(
        [extracted],
        columns=FEATURE_NAMES
    )

    # Predict URL
    prediction = int(model.predict(features)[0])

    # Get prediction confidence
    probabilities = model.predict_proba(features)[0]

    class_index = list(model.classes_).index(prediction)

    confidence = float(probabilities[class_index]) * 100

    # Label mapping used in training report:
    # 0 = Phishing
    # 1 = Legitimate

    if prediction == 0:
        result = "Phishing"
    else:
        result = "Legitimate"

    return {
        "url": url,
        "prediction": result,
        "confidence": round(confidence, 2),
        "features": {
            name: value
            for name, value in zip(FEATURE_NAMES, extracted)
        }
    }


# Run directly from terminal
if __name__ == "__main__":

    print("\n================================")
    print("       PHISHDETECT AI")
    print("================================")

    print("\nEnter a URL to check.")

    user_url = input("\nURL: ").strip()

    try:

        result = predict_url(user_url)

        print("\n================================")
        print("          SCAN RESULT")
        print("================================")

        print("URL:", result["url"])
        print("Prediction:", result["prediction"])
        print("Confidence:", str(result["confidence"]) + "%")

        print("\nURL Features:")

        for name, value in result["features"].items():
            print(name, ":", value)

        print("\n================================")

    except Exception as error:

        print("\nError:", error)