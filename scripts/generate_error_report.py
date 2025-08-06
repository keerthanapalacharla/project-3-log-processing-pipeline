import sqlite3
import pandas as pd
import os

# Get current script folder
script_dir = os.path.dirname(os.path.abspath(__file__))

# Path to SQLite database
db_path = os.path.join(script_dir, "..", "db", "logs.db")

# Path to output CSV report
report_path = os.path.join(script_dir, "..", "reports", "error_report_2025-08-01.csv")

# Connect to the database
conn = sqlite3.connect(db_path)

# SQL query to get only ERROR logs
query = """
SELECT timestamp, level, message, user_id
FROM logs
WHERE level = 'ERROR'
"""

# Read the result into a pandas DataFrame
df = pd.read_sql_query(query, conn)

# Save it as a CSV file
df.to_csv(report_path, index=False)

# Close the connection
conn.close()

print("✅ Error report generated at:", report_path)
