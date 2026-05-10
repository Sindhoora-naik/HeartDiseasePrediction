from flask import Flask, render_template, request
import numpy as np
import pickle

app = Flask(__name__)

# Load trained ML model i not find

model = pickle.load(open("heart_model.pkl", "rb"))

# Home Page

@app.route("/")

def home():
    return render_template("index.html")

# Prediction Route

@app.route("/predict", methods=["POST"])

def predict():

    features = [

        float(request.form["age"]),
        float(request.form["sex"]),
        float(request.form["cp"]),
        float(request.form["trestbps"]),
        float(request.form["chol"]),
        float(request.form["fbs"]),
        float(request.form["restecg"]),
        float(request.form["thalach"]),
        float(request.form["exang"]),
        float(request.form["oldpeak"]),
        float(request.form["slope"]),
        float(request.form["ca"]),
        float(request.form["thal"])

    ]

    final_features = np.array([features])

    prediction = model.predict(final_features)

    if prediction[0] == 1:

        result = "✅ low Risk of Heart Disease"

    else:

        result = " ⚠ High Risk of Heart Disease"

    return render_template(
        "index.html",
        prediction_text=result
    )

# Run Flask

if __name__ == "__main__":
    app.run(debug=True)