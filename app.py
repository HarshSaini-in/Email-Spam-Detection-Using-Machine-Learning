
from flask import Flask, render_template, request
import joblib
from pathlib import Path

app = Flask(__name__)

# Get the current project directory
BASE_DIR = Path(__file__).resolve().parent

# Define model file paths
MODEL_PATH = BASE_DIR / "models" / "spam_classifier.pkl"
VECTORIZER_PATH = BASE_DIR / "models" / "tfidf_vectorizer.pkl"

# Check whether model files exist
if not MODEL_PATH.exists():
    raise FileNotFoundError(
        f"Model file not found: {MODEL_PATH}"
    )

if not VECTORIZER_PATH.exists():
    raise FileNotFoundError(
        f"Vectorizer file not found: {VECTORIZER_PATH}"
    )

# Load trained ML model and TF-IDF vectorizer
model = joblib.load(MODEL_PATH)
tfidf = joblib.load(VECTORIZER_PATH)

print("ML Model loaded successfully!")
print("TF-IDF Vectorizer loaded successfully!")


# Home page
@app.route("/", methods=["GET", "POST"])
def home():

    prediction = None
    email_text = ""

    if request.method == "POST":

        email_text = request.form.get("email", "").strip()

        if email_text:

            # Convert email text into numerical features
            email_vector = tfidf.transform([email_text])

            # Predict email category
            result = model.predict(email_vector)[0]

            if result == 1:
                prediction = "Spam"
            else:
                prediction = "Ham"

    return render_template(
        "index.html",
        prediction=prediction,
        email_text=email_text
    )


if __name__ == "__main__":
    app.run(debug=True)
