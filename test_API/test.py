import requests

url = "http://127.0.0.1:5000"
data = {
    "encoded_model": 5,
    "encoded_model_year": 2018,
    "Liters": 2.0,
    "encoded_brand": 3,
    "transmission_type": 1,
    "encoded_int_col": 2,
    "gear_type": 1,
    "Flat": 0,
    "encoded_ext_col": 4,
    "Cylinder": 4
}

response = requests.post(url, json=data)
print(response.status_code)  # Kiểm tra mã phản hồi
print(response.text)  # Kiểm tra nội dung phản hồi từ API
