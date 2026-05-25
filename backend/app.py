from flask import Flask, request, jsonify
from flask_cors import CORS
import numpy as np
import pickle

# إنشاء Flask App
app = Flask(__name__)

# السماح لـ React بالاتصال
CORS(app)

# =========================
# تحميل المودل
# =========================
with open("../model/model.pkl", "rb") as file:
    model = pickle.load(file)

# =========================
# تحميل Feature Importance
# =========================
with open("../model/feature_importance.pkl", "rb") as file:
    importances = pickle.load(file)

# =========================
# تحميل أسماء الأعمدة
# =========================
with open("../model/feature_names.pkl", "rb") as file:
    feature_names = pickle.load(file)

print("AI QA Bug Prediction API is running 🚀")

# =========================
# Predict Endpoint
# =========================
@app.route("/predict", methods=["POST"])
def predict():

    # استقبال JSON
    data = request.json

    # تحويل features إلى numpy array
    features = np.array(data["features"]).reshape(1, -1)

    # Prediction
    prediction = model.predict(features)[0]

    # Probability
    probability = model.predict_proba(features)[0][1]

    # Result text
    result = "Bug Likely" if prediction == 1 else "No Bug"

    # =========================
    # Top Risk Factors
    # =========================
    feature_importance_list = list(zip(feature_names, importances))

    sorted_features = sorted(
        feature_importance_list,
        key=lambda x: x[1],
        reverse=True
    )

    top_features = sorted_features[:5]

    # =========================
    # Response
    # =========================
    return jsonify({
        "prediction": result,
        "risk_probability": round(probability * 100, 2),
        "top_risk_factors": [
            {
                "feature": feature,
                "importance": float(importance)
            }
            for feature, importance in top_features
        ]
    })

# =========================
# تشغيل السيرفر
# =========================
if __name__ == "__main__":
    app.run(debug=True)
    from flask_cors import CORS

app = Flask(__name__)
CORS(app)
