import streamlit as st
import pandas as pd
import numpy as np
import joblib
from catboost import CatBoostClassifier
import os

# --- Path Configuration ---
# Get the absolute path of the directory where this script is located
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
# Build absolute paths to the model files
MODEL_PATH = os.path.join(SCRIPT_DIR, 'models', 'catboost_model_optimized.pkl')
SCALER_PATH = os.path.join(SCRIPT_DIR, 'models', 'minmax_scaler.pkl')
ENCODER_PATH = os.path.join(SCRIPT_DIR, 'models', 'label_encoder.pkl')

# --- Debugging (Simplified) ---
# You can comment these out once you confirm it's working
print(f"Script directory: {SCRIPT_DIR}")
print(f"Looking for model at: {MODEL_PATH}")
print(f"Looking for scaler at: {SCALER_PATH}")
print(f"Looking for encoder at: {ENCODER_PATH}")
# --- End Debug ---


# Define the feature list in the correct order (from your notebook)
FEATURE_LIST = [
    'Age', 'Gender', 'Temperature (C)', 'Humidity', 'Wind Speed (km/h)',
    'nausea', 'joint_pain', 'abdominal_pain', 'high_fever', 'chills',
    'fatigue', 'runny_nose', 'pain_behind_the_eyes', 'dizziness',
    'headache', 'chest_pain', 'vomiting', 'cough', 'shivering',
    'asthma_history', 'high_cholesterol', 'diabetes', 'obesity', 'hiv_aids',
    'nasal_polyps', 'asthma', 'high_blood_pressure', 'severe_headache',
    'weakness', 'trouble_seeing', 'fever', 'body_aches', 'sore_throat',
    'sneezing', 'diarrhea', 'rapid_breathing', 'rapid_heart_rate',
    'pain_behind_eyes', 'swollen_glands', 'rashes', 'sinus_headache',
    'facial_pain', 'shortness_of_breath', 'reduced_smell_and_taste',
    'skin_irritation', 'itchiness', 'throbbing_headache', 'confusion',
    'back_pain', 'knee_ache'
]

# Separate symptoms from other features for the UI
SYMPTOM_LIST = FEATURE_LIST[5:]
NUMERICAL_FEATURES = FEATURE_LIST[:5]

# --- Model Loading ---
@st.cache_resource
# --- *** FIX *** ---
# Was: def load_model(model_.py):
def load_model(model_path):
# --- *** END FIX *** ---
    """Loads the CatBoost model."""
    try:
        model = joblib.load(model_path)
        print(f"SUCCESS: Loaded {model_path}")
        return model
    except FileNotFoundError:
        st.error(f"Error: Model file not found at {model_path}. Please check the path and ensure the 'models' directory is in the same folder as 'app.py'.")
        print(f"ERROR: File not found at {model_path}")
        return None
    except Exception as e:
        st.error(f"Error loading model: {e}")
        return None

@st.cache_resource
def load_artifact(artifact_path):
    """Loads the scaler or label encoder."""
    try:
        artifact = joblib.load(artifact_path)
        print(f"SUCCESS: Loaded {artifact_path}")
        return artifact
    except FileNotFoundError:
        st.error(f"Error: Artifact file not found at {artifact_path}. Make sure the .pkl files are in the 'models' directory.")
        print(f"ERROR: File not found at {artifact_path}")
        return None
    except Exception as e:
        st.error(f"Error loading artifact: {e}")
        return None

# --- Load Artifacts ---
# Use the absolute paths defined at the top
model = load_model(MODEL_PATH)
scaler = load_artifact(SCALER_PATH)
label_encoder = load_artifact(ENCODER_PATH)


# --- Page Configuration ---
st.set_page_config(
    page_title="Disease Prognosis Predictor",
    page_icon="🩺",
    layout="wide"
)

# --- Sidebar (User Input) ---
st.sidebar.header("Patient & Weather Information")
st.sidebar.write("Please provide the following details:")

# Numerical Inputs
age = st.sidebar.number_input("Age", min_value=1, max_value=100, value=50)
gender_options = {"Male": 0, "Female": 1}
gender = st.sidebar.selectbox("Gender", options=list(gender_options.keys()))
temp = st.sidebar.slider("Temperature (C)", min_value=-20.0, max_value=45.0, value=20.0)
humidity = st.sidebar.slider("Humidity (%)", min_value=0.0, max_value=1.0, value=0.5, format="%.2f")
wind_speed = st.sidebar.slider("Wind Speed (km/h)", min_value=0.0, max_value=35.0, value=10.0)

# Symptom Input
st.sidebar.header("Symptoms")
selected_symptoms = st.sidebar.multiselect(
    "Select all symptoms that apply:",
    options=SYMPTOM_LIST
)

# --- Main Page (Prediction Output) ---
st.title("🩺 Weather-Related Disease Prognosis")
st.write(
    "This app uses a CatBoost machine learning model to predict a likely prognosis "
    "based on patient information, weather conditions, and symptoms."
)

if st.sidebar.button("Predict Prognosis", type="primary"):
    
    # --- *** NEW CHECK *** ---
    # Check if any symptoms are selected
    if not selected_symptoms:
        st.info("Please select at least one symptom to get a prediction.")
    # --- *** END NEW CHECK *** ---

    elif model and scaler and label_encoder:
        # 1. Create the input dictionary
        input_data = {feature: 0 for feature in FEATURE_LIST}
        
        # 2. Update with numerical values
        input_data['Age'] = age
        input_data['Gender'] = gender_options[gender]
        input_data['Temperature (C)'] = temp
        input_data['Humidity'] = humidity
        input_data['Wind Speed (km/h)'] = wind_speed
        
        # 3. Update with selected symptoms
        for symptom in selected_symptoms:
            if symptom in input_data:
                input_data[symptom] = 1
                
        # 4. Create DataFrame in the correct order
        input_df = pd.DataFrame([input_data], columns=FEATURE_LIST)
        
        # 5. Scale the data
        try:
            scaled_data = scaler.transform(input_df)
            
            # 6. Make prediction
            prediction_encoded = model.predict(scaled_data)
            prediction_proba = model.predict_proba(scaled_data)
            
            # 7. Decode prediction
            prediction_label = label_encoder.inverse_transform(prediction_encoded)[0]
            
            confidence = np.max(prediction_proba) * 100
            
            # 8. Display results
            st.success(f"### Predicted Prognosis: **{prediction_label}**")
            st.info(f"**Confidence:** {confidence:.2f}%")
            
            with st.expander("Show Detailed Probabilities"):
                proba_df = pd.DataFrame(
                    prediction_proba, 
                    columns=label_encoder.classes_,
                    index=["Probability"]
                ).T.sort_values(by="Probability", ascending=False)
                
                proba_df["Probability"] = proba_df["Probability"].apply(lambda x: f"{x*100:.2f}%")
                st.dataframe(proba_df, use_container_width=True)

        except Exception as e:
            st.error(f"An error occurred during prediction: {e}")
            st.error("Please ensure the 'models' directory is present and contains the correct .pkl files.")

    else:
        st.error("Model or artifacts are not loaded. Please check file paths.")

st.sidebar.markdown("---")
st.sidebar.write("Based on the notebook 'weather_disease.ipynb'.")