import requests

BASE_URL = "http://127.0.0.1:5000"

# GET Request
response = requests.get(
    BASE_URL + "/employees",
    timeout=5
)

print("GET Status:", response.status_code)
print("GET Response:", response.json())

# POST Request
data = {
    "name": "Aby",
    "department": "Engineering"
}

response = requests.post(
    BASE_URL + "/employees",
    json=data,
    timeout=5
)

print("POST Status:", response.status_code)
print("POST Response:", response.json())
