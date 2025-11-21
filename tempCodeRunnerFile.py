from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np
import pandas as pd

app = Flask(__name__)

import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(BASE_DIR, "model", "car_price_model.pkl"), "rb") as file:
    model = pickle.load(file)

with open(os.path.join(BASE_DIR, "model", "scaler.pkl"), "rb") as file:
    scaler = pickle.load(file)

@app.route("/predict", methods=["GET", "POST"])
def predict():
    prediction = None  # Giá trị mặc định
    try:
        if request.method == "POST":
            data = request.json or request.form
            print("Dữ liệu nhận được:", data)  # Kiểm tra đầu vào

            df = pd.DataFrame([data])
            required_features = [
                "encoded_brand", "encoded_model", "model_year", "encoded_model_year", "log10_milage",
                "encoded_fuel_type", "HP", "Liters",
                "Cylinder", "Straight", "Flat", "gear_type", "transmission_type", "speed_value",
                "encoded_ext_col", "encoded_int_col", "encoded_accident"
            ]

            # Kiểm tra danh sách cột trước khi chọn
            print("Các cột hiện có:", df.columns)

            df = df[required_features]
            df_scaled = scaler.transform(df)
            df_scaled = pd.DataFrame(df_scaled, columns=required_features)
            df_scaled = df_scaled.drop(columns=["Straight", "encoded_fuel_type", "speed_value","encoded_accident", "model_year", "HP"])
            df_scaled = df_scaled.to_numpy()
            try:
                prediction = round(float(model.predict(df_scaled)[0]), 2)
                print("Giá xe dự đoán:", prediction)  # Kiểm tra giá trị dự đoán

                return jsonify({"predicted_price": prediction})  # Trả về JSON cho JS

            except Exception as e:
                print(f"Lỗi: {e}")
                return jsonify({"error": str(e)})

        return render_template("index2.html", predicted_price=prediction)

    except Exception as e:
        print(f"Lỗi xảy ra: {e}")
        return jsonify({"error": str(e)})  # Trả về lỗi để debug

if __name__ == "__main__":
    app.run(debug=True)
