import json
import joblib
import numpy as np
import pandas as pd
from pathlib import Path


ROOT_PATH = Path(__file__).parent.parent


def crop_recommendation(n, p, k, temp, humidity, ph, rainfall):
    model_path = ROOT_PATH / "model" / "crop_recommendation_rf_clf_model_v1.joblib"
    json_path = ROOT_PATH / "model" / "crop_recommendation_rf_clf_model_v1_artifacts.json"

    # Load artifacts and model
    with open(json_path, 'r') as f:
        data = json.load(f)
        print("Artifacts loaded from disk")

    model = joblib.load(model_path)
    print("Model loaded from disk.")

    crops_data = data['outputs']

    # Inputs
    input_data = {
        "N (ppa)": [n],
        "P (ppa)": [p],
        "K (ppa)": [k],
        "temp (C)": [temp],
        "humidity (RH C)": [humidity],
        "ph": [ph],
        "rainfall": [rainfall]
    }
    # Convert to DataFrame with correct feature names
    input = pd.DataFrame(input_data)

    # Predict
    crop_idx = model.predict(input)

    # crop_idx = model.predict([[n, p, k, temp, humidity, ph, rainfall]])
    return crops_data[crop_idx[0]]


if __name__ == "__main__":
    pass
    print(crop_recommendation(n=90, p=42, k=43, temp=18, humidity=82, ph=6.5, rainfall=202.93))


