# Internet of Things Laboratory (`EE129IU`)

ESP8266 sensor/actuator firmware, Python Flask REST + MQTT backend services, SQLite telemetry storage, Tkinter device simulation, and MIT App Inventor mobile dashboard projects developed for the **Internet of Things Laboratory (`EE129IU`)** course.

## Related Standalone IoT Project Repositories

Major end-to-end projects developed alongside this course are maintained in dedicated standalone repositories:
- **Full-Stack Smart Hotel IoT Management System:** [`https://github.com/chunguyenphuocloc/smart-hotel-iot`](https://github.com/chunguyenphuocloc/smart-hotel-iot)
- **ESP32 & ESP8266 Custom SmartHome PCB Hardware & 99-Node MQTTS Simulator:** [`https://github.com/chunguyenphuocloc/smarthome-esp-hw-simulator`](https://github.com/chunguyenphuocloc/smarthome-esp-hw-simulator)

## Laboratory Index

| Lab | Topic | Included Files / Status | Directory |
|---|---|---|---|
| **Lab 01** | ESP8266 Multi-Sensor Node | `Lab1_sensor.ino` (ESP8266 Wi-Fi + `PubSubClient` MQTT client reading DHT11 on `GPIO4` & LDR on `A0`, controlling Relay on `GPIO14`), `secrets.example.h`, and NodeMCU wiring table `iot-wiring-lab-01.xlsx` | [`labs/lab-01-esp8266-multi-sensor-node/`](labs/lab-01-esp8266-multi-sensor-node/) |
| **Lab 02** | App Inventor & ESP32 Control | Report only, source code not included | — |
| **Lab 03** | Web Dashboard & Database Analysis | Report only, source code not included | — |
| **Lab 04** | Voice-Controlled IoT Dashboard | Report only, source code not included | — |
| **Lab 05** | React Native with MQTT over TLS | Report only, source code not included | — |
| **Lab 06** | Scalable React Native, MQTT & SQLite | Report only, source code not included | — |
| **Lab 07** | Interactive MQTT Dashboard & Device Simulator | `init_db.py` (SQLite `sensor_data` & `device_status` tables), `iot_app.py` (Flask REST API + `paho-mqtt` bridge), `device_gui.py` (Tkinter virtual device GUI), `.env.example`, and `IoT_DashboardLAB7.aia` (MIT App Inventor archive) | [`labs/lab-07-interactive-mqtt-dashboard/`](labs/lab-07-interactive-mqtt-dashboard/) |

## Security & Credential Configuration

All hardcoded Wi-Fi SSIDs, passwords, and MQTT broker credentials have been removed and replaced with configuration templates:
- **Lab 01 (`ESP8266`):** Edit [`labs/lab-01-esp8266-multi-sensor-node/src/secrets.example.h`](labs/lab-01-esp8266-multi-sensor-node/src/secrets.example.h) (or copy to `secrets.h`) with your Wi-Fi and MQTT broker settings before flashing.
- **Lab 07 (`Flask` + `Tkinter` + `.aia`):** Copy [`labs/lab-07-interactive-mqtt-dashboard/src/.env.example`](labs/lab-07-interactive-mqtt-dashboard/src/.env.example) to `.env` or set `MQTT_HOST`, `MQTT_USERNAME`, and `MQTT_PASSWORD` in your environment. In MIT App Inventor, import `IoT_DashboardLAB7.aia` and enter your broker details in `Screen1`.

## Tools & Technologies Used in Included Files

- **Hardware & Firmware (Lab 01):** ESP8266 (NodeMCU), DHT11 temperature/humidity sensor (`D2`/`GPIO4`), LDR analog light sensor (`A0`), 5V Relay (`D5`/`GPIO14`), Arduino C++ (`ESP8266WiFi.h`, `PubSubClient.h`, `DHT.h`)
- **Backend, Simulator & Mobile (Lab 07):** Python 3 (`Flask`, `flask-cors`, `sqlite3`, `paho-mqtt`, `tkinter`, `requests`), MIT App Inventor 2 (`IoT_DashboardLAB7.aia`)
