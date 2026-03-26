from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import pandas as pd
import numpy as np
import os
from model import train_model

app = Flask(__name__)
CORS(app)

# 🔥 Load data and train model once
df = pd.read_csv('data/sales_data.csv')
model = train_model(df)


# ✅ Home route (UI)
@app.route('/')
def home():
    return render_template('index.html')


# ✅ Prediction route
@app.route('/predict', methods=['POST'])
def predict():
    data = request.json

    product = data['product']
    location = data['location']
    price = float(data['price'])
    discount = float(data['discount'])

    # Create input dataframe
    input_df = pd.DataFrame({
        'product': [product],
        'location': [location],
        'price': [price],
        'discount': [discount]
    })

    # Convert categorical to dummy
    input_df = pd.get_dummies(input_df)

    # Align columns with trained model
    for col in model.feature_names_in_:
        if col not in input_df:
            input_df[col] = 0

    input_df = input_df[model.feature_names_in_]

    # Prediction
    prediction = model.predict(input_df)

    # 🔥 Feature importance
    if hasattr(model, "feature_importances_"):
        feature_importance = model.feature_importances_
    else:
        feature_importance = np.abs(model.coef_)

    return jsonify({
        'prediction': round(prediction[0], 2),
        'features': list(model.feature_names_in_),
        'importance': feature_importance.tolist()
    })


# ✅ Run app
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))  # Render provides PORT via environment
    app.run(host="0.0.0.0", port=port, debug=True)