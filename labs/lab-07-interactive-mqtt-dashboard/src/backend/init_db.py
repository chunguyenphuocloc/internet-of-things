import sqlite3

# Tên file database (sẽ tự tạo nếu chưa có)
DB_NAME = "iot_lab7.db"

# Kết nối database
conn = sqlite3.connect(DB_NAME)
cursor = conn.cursor()

# =========================
# TABLE: sensor_data
# =========================
cursor.execute("""
CREATE TABLE IF NOT EXISTS sensor_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    temperature REAL,
    humidity REAL,
    light REAL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# =========================
# TABLE: device_status
# =========================
cursor.execute("""
CREATE TABLE IF NOT EXISTS device_status (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    device TEXT,
    status TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# Lưu thay đổi
conn.commit()
conn.close()

print("Database created successfully!")