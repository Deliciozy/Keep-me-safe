import requests
import time

print("Starting ESP32 Simulator...")

# The URL of our backend API
url = "http://localhost:8000/api/alert"

# The fake alert data
data = {
    "device_id": "Sim-Cam-01",
    "alert_type": "motion",
    "message": "Suspicious person detected."
}

# Wait a few seconds, then trigger an alert!
time.sleep(3)
print("Sending fake alert to the backend...")
response = requests.post(url, json=data)

print(f"Server responded: {response.json()}")