import joblib

from utils.preprocessing import clean_resume

# ---------------------------------------
# Load Saved Files
# ---------------------------------------

model = joblib.load("models/resume_classifier.pkl")
tfidf = joblib.load("models/tfidf_vectorizer.pkl")
label_encoder = joblib.load("models/label_encoder.pkl")


# ---------------------------------------
# Prediction Function
# ---------------------------------------

def predict_resume_category(resume_text):

    # Clean Resume
    cleaned_resume = clean_resume(resume_text)

    # Convert into TF-IDF vector
    vector = tfidf.transform([cleaned_resume])

    # Predict Category
    prediction = model.predict(vector)

    # Convert numerical label into category name
    category = label_encoder.inverse_transform(prediction)

    return category[0]