from flask import Flask, request, jsonify
import sqlite3
from datetime import datetime
import os

app = Flask(__name__)
DB_PATH = 'aiotdb.db'

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    print("Clearing old database records...")
    c.execute('DROP TABLE IF EXISTS sensors')
    c.execute('''
        CREATE TABLE IF NOT EXISTS sensors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            temperature REAL,
            humidity REAL,
            device_id TEXT,
            rssi INTEGER,
            ip TEXT
        )
    ''')
    conn.commit()
    conn.close()

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'ok'}), 200

@app.route('/sensor', methods=['POST'])
def receive_sensor_data():
    data = request.json
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    temp = data.get('temperature')
    hum = data.get('humidity')
    device_id = data.get('device_id', 'unknown')
    rssi = data.get('rssi', 0)
    ip = data.get('ip', '0.0.0.0')

    if temp is None or hum is None:
        return jsonify({'error': 'Temperature and humidity are required'}), 400

    try:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute('''
            INSERT INTO sensors (timestamp, temperature, humidity, device_id, rssi, ip)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (timestamp, temp, hum, device_id, rssi, ip))
        conn.commit()
        conn.close()
        # Optionally print to console so we can see it in logs
        print(f"[{timestamp}] inserted: Temp={temp}, Hum={hum}, ID={device_id}")
        return jsonify({'message': 'Data inserted successfully'}), 201
    except Exception as e:
        print(f"DB Insert Error: {e}")
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    init_db()
    # Run on port 5000
    app.run(host='0.0.0.0', port=5000)
