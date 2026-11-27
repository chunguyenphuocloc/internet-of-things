# Lab 07: Interactive MQTT Dashboard and Desktop Device Simulator

## Objective
Implement an integrated IoT telemetry and actuator control system combining a **Flask REST + MQTT backend** (`iot_app.py`), a **SQLite database** (`init_db.py`), a **Python Tkinter desktop virtual device simulator** (`device_gui.py`), and a **MIT App Inventor Android application** (`IoT_DashboardLAB7.aia`).

## Tools & Stack
- **Backend (`src/backend/`):** Python 3, `Flask`, `flask-cors`, `sqlite3`, `paho-mqtt` (MQTT over TCP port `1883` with username/password authentication)
- **Desktop Device Simulator (`src/gui/`):** Python 3, `tkinter`, `requests`, `paho-mqtt`
- **Mobile Dashboard (`src/`):** MIT App Inventor 2 (`IoT_DashboardLAB7.aia`)

## Directory Structure (`5` files)
- [`src/.env.example`](src/.env.example) — Environment variable template (`MQTT_HOST`, `MQTT_PORT=1883`, `MQTT_USERNAME`, `MQTT_PASSWORD`, `FLASK_URL=http://127.0.0.1:5000`).
- [`src/backend/init_db.py`](src/backend/init_db.py) — Creates the SQLite database `iot_lab7.db` with two tables:
  - `sensor_data (id, temperature, humidity, light, created_at)`
  - `device_status (id, device, status, created_at)`
- [`src/backend/iot_app.py`](src/backend/iot_app.py) — Flask server and MQTT publisher providing:
  - `GET /` — Health check endpoint.
  - `POST /api/sensor` — Inserts `{temperature, humidity, light}` into `sensor_data` and publishes values to MQTT topics `iot/sensor/temperature`, `iot/sensor/humidity`, and `iot/sensor/light`.
  - `GET /api/sensor/latest` — Returns the most recent row from `sensor_data`.
  - `POST /api/control` — Inserts `{device, status}` into `device_status` and publishes `status` to MQTT topic `iot/device/<device>`.
- [`src/gui/device_gui.py`](src/gui/device_gui.py) — Tkinter GUI window (`"IoT Virtual Device - Lab 7"`) that subscribes to `iot/device/light`, `iot/device/fan`, and `iot/device/dc_motor` to update live actuator labels (`Light`, `Fan`, `Motor`), and sends simulated temperature (`20`–`35 °C`), humidity (`40`–`80 %`), and light (`100`–`900 lx`) readings via HTTP `POST` to `http://127.0.0.1:5000/api/sensor`.
- [`src/IoT_DashboardLAB7.aia`](src/IoT_DashboardLAB7.aia) — MIT App Inventor mobile dashboard project (with `Screen1.scm` broker credentials sanitized to placeholders).

## How to Run
```bash
cd src
# 1. Set environment variables (or export from .env.example)
# 2. Initialize the SQLite database (creates iot_lab7.db)
python backend/init_db.py

# 3. Start the Flask REST + MQTT server on http://127.0.0.1:5000
python backend/iot_app.py

# 4. In a second terminal, launch the Tkinter virtual device GUI
python gui/device_gui.py
```

## My Contribution

TODO
