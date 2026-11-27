import os
from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
import paho.mqtt.client as mqtt

# =========================
# FLASK
# =========================
app = Flask(__name__)
CORS(app)

DB_NAME = "iot_lab7.db"

# =========================
# MQTT
# =========================
MQTT_HOST = os.getenv("MQTT_HOST", "your-broker.cloud.shiftr.io")
MQTT_PORT = 1883
MQTT_USERNAME = os.getenv("MQTT_USERNAME", "YOUR_MQTT_USERNAME")
MQTT_PASSWORD = os.getenv("MQTT_PASSWORD", "YOUR_MQTT_PASSWORD")

def on_connect(client, userdata, flags, rc):
    print("MQTT CONNECT:", rc)

def on_disconnect(client, userdata, rc):
    print("MQTT DISCONNECT:", rc)

mqtt_client = mqtt.Client()
mqtt_client.username_pw_set(MQTT_USERNAME, MQTT_PASSWORD)

mqtt_client.on_connect = on_connect
mqtt_client.on_disconnect = on_disconnect

mqtt_client.connect(MQTT_HOST, MQTT_PORT, 60)
mqtt_client.loop_start()

# =========================
# DATABASE
# =========================
def get_db():
    return sqlite3.connect(DB_NAME)

# =========================
# TEST
# =========================
@app.route("/")
def home():
    return "IoT Lab 7 Flask Server is running."

# =========================
# SAVE SENSOR
# =========================
@app.route("/api/sensor", methods=["POST"])
def save_sensor():
    data = request.get_json(force=True)   # 🔥 fix lỗi 415

    try:
        temperature = float(data.get("temperature", 0))
        humidity = float(data.get("humidity", 0))
        light = float(data.get("light", 0))
    except:
        return jsonify({"error": "Invalid data"}), 400

    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO sensor_data (temperature, humidity, light) VALUES (?, ?, ?)",
        (temperature, humidity, light)
    )
    conn.commit()
    conn.close()

    # MQTT publish
    mqtt_client.publish("iot/sensor/temperature", temperature)
    mqtt_client.publish("iot/sensor/humidity", humidity)
    mqtt_client.publish("iot/sensor/light", light)

    print(f"SENSOR -> T:{temperature} H:{humidity} L:{light}")

    return jsonify({"message": "Sensor saved"})

# =========================
# GET SENSOR
# =========================
@app.route("/api/sensor/latest", methods=["GET"])
def get_latest_sensor():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        SELECT temperature, humidity, light
        FROM sensor_data
        ORDER BY id DESC LIMIT 1
    """)
    row = cur.fetchone()
    conn.close()

    if row:
        return jsonify({
            "temperature": row[0],
            "humidity": row[1],
            "light": row[2]
        })

    return jsonify({
        "temperature": 0,
        "humidity": 0,
        "light": 0
    })

# =========================
# CONTROL
# =========================
@app.route("/api/control", methods=["POST"])
def control_device():
    data = request.get_json(force=True)   # 🔥 fix 415 luôn

    device = data.get("device")
    status = data.get("status")

    if not device or not status:
        return jsonify({"error": "Missing data"}), 400

    print("API CONTROL:", device, status)

    mqtt_client.publish(f"iot/device/{device}", status)

    print("MQTT SEND:", device, status)

    return jsonify({
        "device": device,
        "status": status
    })

# =========================
# RUN
# =========================
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)