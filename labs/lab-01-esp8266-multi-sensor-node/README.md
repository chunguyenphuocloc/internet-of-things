# Lab 01: ESP8266 Multi-Sensor Node

## Objective
Connect an ESP8266 (NodeMCU) microcontroller to Wi-Fi and an MQTT broker (`PubSubClient`, port `1883`) to publish periodic DHT11 humidity and LDR light-level readings and control a digital relay output via subscribed MQTT commands.

## Hardware & Tools
- **Microcontroller:** ESP8266 (NodeMCU)
- **Sensors & Actuators (verified in [`src/Lab1_sensor.ino`](src/Lab1_sensor.ino) and [`docs/iot-wiring-lab-01.xlsx`](docs/iot-wiring-lab-01.xlsx)):**
  - **DHT11** temperature & humidity sensor connected to `GPIO4` (`D2` on NodeMCU, powered by `3V3` and `GND`)
  - **LDR** ambient light sensor connected to analog pin `A0`
  - **Relay Module** connected to `GPIO14` (`D5` on NodeMCU, `Vin 5V`)
  - **LED indicators** documented in the wiring table (`D3`, `D4`)
- **Arduino Libraries:** `ESP8266WiFi.h`, `PubSubClient.h`, `DHT.h`

## Directory Structure (`3` files)
- [`src/Lab1_sensor.ino`](src/Lab1_sensor.ino) — ESP8266 firmware connecting to Wi-Fi and MQTT (port `1883`), publishing `"<humidity>,<lightLevel>"` every 5 seconds to topic `home/sensors`, and subscribing to `home/control` to switch `RELAY1` (`GPIO14`) `HIGH` on `"light1_on"` and `LOW` on `"light1_off"`.
- [`src/secrets.example.h`](src/secrets.example.h) — Header template defining placeholder macros `WIFI_SSID`, `WIFI_PASSWORD`, `MQTT_SERVER`, `MQTT_USER`, and `MQTT_PASSWORD`.
- [`docs/iot-wiring-lab-01.xlsx`](docs/iot-wiring-lab-01.xlsx) — NodeMCU pin wiring specification spreadsheet for DHT11, Relay, LDR, and LEDs.

## How to Run
1. Update the placeholder macros in [`src/secrets.example.h`](src/secrets.example.h) (or copy to `secrets.h` and update `#include`) with your Wi-Fi SSID/password and MQTT broker credentials.
2. Open [`src/Lab1_sensor.ino`](src/Lab1_sensor.ino) in the Arduino IDE, select **NodeMCU 1.0 (ESP-12E Module)**, and upload to the board.
3. Open the Serial Monitor at `115200` baud to observe `<humidity>,<lightLevel>` readings published to `home/sensors` every 5 seconds, and publish `"light1_on"` or `"light1_off"` to `home/control` to toggle the relay on `GPIO14`.

## My Contribution

TODO
