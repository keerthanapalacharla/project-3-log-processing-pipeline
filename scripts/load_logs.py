import json
import sqlite3
import os

# Get the folder where this script is located
script_dir = os.path.dirname(os.path.abspath(__file__))

# Path to the JSON file
log_file = os.path.join(script_dir, "..", "data", "logs", "app_log_2025-08-01.json")

# Path to the database
db_path = os.path.join(script_dir, "..", "db", "logs.db")

# Read the JSON log file
with open(log_file, "r") as f:
    logs = json.load(f)

# Connect to the SQLite database (it will create if it doesn't exist)
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Create table if not exists
cursor.execute("""
CREATE TABLE IF NOT EXISTS logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT,
    level TEXT,
    message TEXT,
    user_id INTEGER
)
""")

# Insert logs into the table
for log in logs:
    cursor.execute("""
        INSERT INTO logs (timestamp, level, message, user_id)
        VALUES (?, ?, ?, ?)
    """, (
        log["timestamp"],
        log["level"],
        log["message"],
        log["user_id"]
    ))

# Save (commit) the changes
conn.commit()

# Close the connection
conn.close()

print("✅ Logs loaded successfully into the database.")
