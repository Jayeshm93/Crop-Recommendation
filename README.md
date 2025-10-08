## Crop Recommendation System

**Predict the most suitable crop for given soil nutrients and weather
conditions using a trained Random Forest model with a clean Streamlit
UI and a lightweight Web UI + API server.**

---

### Problem statement
Selecting the right crop for a field depends on **multiple interacting 
factors (N, P, K, temperature, humidity, pH, rainfall),** making manual
decisions error-prone and inconsistent, this project provides a fast,
consistent recommender with UI and API so users can pick crops based on
objective feature inputs.

---

### Dataset
Source CSV: notebook/Crop_recommendation.csv used for training with
columns: N, P, K, temp, humidity, ph, rainfall, crops.

---

### Tech stack
**Modeling:** Python, NumPy, Pandas, scikit-learn (RandomForestClassifier), 
Joblib for persisted artifacts.

**Backend/API:** Lightweight Python server (Flask/FastAPI style in server.py), JSON contract for predictions.

**Frontend:**

- Streamlit single-page app for rapid local use.

- Minimal web UI (HTML + CSS + JS) calling the API for demonstrations.

---

### Project structure

- **client/**
 
    website interface to user friendly inputs and outputs


- **model/**

    - crop_recommendation_rf_clf_model_v1.joblib - persisted classifier.

    - crop_recommendation_rf_clf_model_v1_artifacts.json - version,
    metrics, ordered feature list, outputs, sample counts.


- **notebooks/Crop_Recommendation.ipynb.ipynb:** training flow described
in the query with EDA and model selection.


- **server/**
- **server.py:** loads artifacts/model and exposes prediction endpoint.

- **util.py:** utility helpers for input validation, preprocessing, 
model I/O.


- **ui/ streamlit_ui.py:** Streamlit interface wiring inputs to inference.



### Features
**Input features:** N (ppa), P (ppa), K (ppa), temp (°C), humidity (RH),
pH, rainfall (mm).

**Outputs:** Predicted crop label from trained classes stored in 
artifacts.json. Consistent train–serve feature order enforced by artifacts.

**Two UIs:** Streamlit for fast local testing, and a lightweight web 
page calling the server API.

---

### How to run

1. Environment:

   Python 3.10–3.12 recommended to use.


2. Install: 
   ```bash
   Create a virtual environment and install dependencies:
   
   pip install -r requirements.txt

   

3. Start API Server:
   ```bash
   # Run when user have ti interact with web 
   python server.py
   

4. Start Streamlit and Web UI :
   ```bash
   streamlit run streamlit_ui.py
   OR
   app.html

---

### API contract

**Endpoint:** POST /predict (as implemented in server.py)

**Request body (JSON):**

{ "N": 0, "P": 0, "K": 0, "temp": 0.0, "humidity": 0.0, "ph": 0.0, 
"rainfall": 0.0 }

**Response body (JSON):**

{ "crop": "rice", "probabilities": { "rice": 0.85, "wheat": 0.10, ... }}
— shape may vary by server.py implementation.

**Note:** Validate numeric ranges for agronomic realism before calling
the API, util.py can be extended for checks.


---


### Training notebook highlights

**EDA:** distributions per feature, pairplot, correlation heatmap.

**Outliers:** IQR-based filter function provided (commented for global
application).

**Encoding:** crops mapped to categorical codes for multi-class 
classification.

**Models tried:** Logistic Regression, SVC, and Random Forest; Random 
Forest selected as best.

**Metrics:** classification report, confusion matrix; high diagonal 
concentration observed.

**Persistence:** model saved via Joblib; artifacts JSON saved with 
metadata and feature ordering.

---

### Results / metrics
**Reported accuracy:** **99%** on held‑out evaluation with 
RandomForestClassifier.

**Artifacts include:** model_type, version, accuracy, inputs 
(ordered feature list), outputs (class labels), feature_count, training_samples.

**Caution:** High accuracy may reflect dataset separability, 
validate with additional field data and stress tests.

---

### Streamlit and Web UI
Designed for quick local validation by agronomists and engineers.

**Provides a simple Streamlt and Web form for inputs and shows the 
predicted crop.**
![App Screenshot](streamlit_ui schreenshot.png)

![App Screenshot](web_ui_screenshot.png)


---

### Key implementation details
Artifact‑driven inference: artifacts JSON maintains the authoritative, ordered feature list to prevent train–serve skew.

Decoupled interfaces: same utilities power Streamlit UI and API server for consistent predictions.

Lightweight dependencies: scikit-learn + joblib model serving for CPU‑only environments.

---

### Future improvements
- **Calibration and top‑k confidence display for better decision support.**

- **Add other features (like, soil data, previous crop) based on agronomic 
suggestion**

- **Active learning loop with field feedback and seasonality/region 
features.**

- **Model monitoring with drift alerts when feature distributions shift.**

---

### Demo tips
- Test a few realistic profiles (e.g., neutral pH ~6.5–7, mid humidity,
moderate rainfall) to see how crops switch as NPK and weather change.


- Keep an eye on probabilities to avoid overconfident choices in borderline conditions.

---

### Commit and versioning

**Prefer focused commits, e.g.:**

**feat(ui):** Add Streamlit sliders and API wiring

**feat(api):** Expose /predict and schema validation

**chore(model):** Add joblib model and artifacts v1.0

Tag releases, e.g., v1.0 for the first working demo.

---

### License
Recommend MIT or Apache‑2.0.

