import os
import tkinter as tk
import random
import requests
import paho.mqtt.client as mqtt

# =========================
# MQTT (GIỐNG BACKEND)
# =========================
MQTT_HOST = os.getenv("MQTT_HOST", "your-broker.cloud.shiftr.io")
MQTT_PORT = 1883
MQTT_USERNAME = os.getenv("MQTT_USERNAME", "YOUR_MQTT_USERNAME")
MQTT_PASSWORD = os.getenv("MQTT_PASSWORD", "YOUR_MQTT_PASSWORD")

FLASK_URL = "http://127.0.0.1:5000"

# =========================
# MQTT CALLBACK
# =========================
def on_connect(client, userdata, flags, rc):
    print("Connected to MQTT:", rc)
    client.subscribe("iot/device/light")
    client.subscribe("iot/device/fan")
    client.subscribe("iot/device/dc_motor")

def on_message(client, userdata, msg):
    topic = msg.topic
    payload = msg.payload.decode()

    print("MQTT RECEIVED:", topic, payload)   # 🔥 debug quan trọng

    if topic == "iot/device/light":
        light_label.config(text=f"Light: {payload}")

    elif topic == "iot/device/fan":
        fan_label.config(text=f"Fan: {payload}")

    elif topic == "iot/device/dc_motor":
        motor_label.config(text=f"Motor: {payload}")

# =========================
# MQTT CLIENT
# =========================
mqtt_client = mqtt.Client()
mqtt_client.username_pw_set(MQTT_USERNAME, MQTT_PASSWORD)

mqtt_client.on_connect = on_connect
mqtt_client.on_message = on_message

mqtt_client.connect(MQTT_HOST, MQTT_PORT, 60)
mqtt_client.loop_start()

# =========================
# SENSOR SEND
# =========================
def send_sensor_data():
    temp = round(random.uniform(25, 35), 2)
    hum = round(random.uniform(50, 80), 2)
    light = round(random.uniform(100, 900), 2)

    data = {
        "temperature": temp,
        "humidity": hum,
        "light": light
    }

    try:
        requests.post(f"{FLASK_URL}/api/sensor", json=data)
        sensor_label.config(
            text=f"Temp: {temp} | Hum: {hum} | Light: {light}"
        )
    except Exception as e:
        sensor_label.config(text=f"Error: {e}")

    root.after(3000, send_sensor_data)

# =========================
# GUI
# =========================
root = tk.Tk()
root.title("IoT Simulator")
root.geometry("400x400")

tk.Label(root, text="IoT Device", font=("Arial", 16)).pack(pady=10)

sensor_label = tk.Label(root, text="Waiting...", font=("Arial", 12))
sensor_label.pack(pady=10)

light_label = tk.Label(root, text="Light: off")
light_label.pack()

fan_label = tk.Label(root, text="Fan: off")
fan_label.pack()

motor_label = tk.Label(root, text="Motor: stop")
motor_label.pack()

send_sensor_data()

root.mainloop()