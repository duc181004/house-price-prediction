import requests

url = "http://127.0.0.1:5000/predict"

# Dữ liệu giả lập dự đoán giá xe với 17 thuộc tính
data = {
    "encoded_brand": 10,
    "encoded_model": 5,
    "model_year": 2020,
    "encoded_model_year": 10,
    "log10_milage": 3.5,
    "encoded_fuel_type": 2,
    "HP": 150,
    "Liters": 3.0,
    "Cylinder": 4,
    "Straight": 0,
    "Flat": 0,
    "gear_type": 1,
    "transmission_type": 1,
    "speed_value": 10,
    "encoded_ext_col": 4,
    "encoded_int_col": 2,
    "encoded_accident": 0

}

# Gửi request đến Flask
response = requests.post(url, json=data)

# Kiểm tra phản hồi từ server
if response.status_code == 200:
    try:
        print("Kết quả dự đoán:", response.json())
    except requests.exceptions.JSONDecodeError:
        print("❌ Lỗi: Phản hồi không phải JSON!")
        print("Nội dung phản hồi:", response.text)
else:
    print("❌ API gặp lỗi!")
    print("Mã phản hồi:", response.status_code)
    print("Nội dung phản hồi:", response.text)  # Hiển thị lỗi để debug