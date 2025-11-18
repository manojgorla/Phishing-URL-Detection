import streamlit as st
import joblib
import os
from src.feature_extraction import extract_features

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "models", "phishing_model.pkl")

# Load model
model = joblib.load(MODEL_PATH)

st.set_page_config(page_title="Phishing URL Detection", page_icon="🛡️")
st.title("🛡️ Phishing URL Detection Dashboard")
st.write("Enter a URL below to check if it's **phishing** or **legitimate**")

url = st.text_input("🔗 Enter URL")

# Must match training features
FEATURE_ORDER = [
    'has_ip',
    'url_length',
    'num_dots',
    'has_at',
    'contains_https',
    'has_dash_domain',
    'count_subdirs',
    'suspicious_word_count',
    'domain_entropy'
]

if st.button("Check URL"):
    try:
        features_dict = extract_features(url)

        # Convert features dict → list in correct order
        features = [features_dict[f] for f in FEATURE_ORDER]

        prediction = model.predict([features])[0]

        if prediction == 1:
            st.error("⚠️ Phishing URL Detected!")
        else:
            st.success("✅ Legitimate URL")

    except KeyError as e:
        st.error(f"Missing feature in extract_features(): {e}")
    except Exception as e:
        st.error(f"An error occurred: {e}")

