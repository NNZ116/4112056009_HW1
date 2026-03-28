import time
import random
import requests

URL = 'http://127.0.0.1:5000/sensor'

def send_fake_data():
    print(f"Starting ESP32 Simulator... sending to {URL}")
    while True:
        payload = {
            'temperature': round(random.uniform(20.0, 35.0), 2),
            'humidity': round(random.uniform(40.0, 70.0), 2),
            'device_id': 'esp32_sim_01',
            'rssi': random.randint(-80, -40),
            'ip': '192.168.1.100'
        }
        try:
            response = requests.post(URL, json=payload, timeout=2)
            print(f"Sent HTTP POST: {payload}, Status: {response.status_code}")
        except Exception as e:
            print(f"Failed to send data (is Flask running?): {e}")
        time.sleep(5)

if __name__ == '__main__':
    send_fake_data()
