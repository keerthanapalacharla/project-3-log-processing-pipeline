import subprocess
import os

# Get current script path
script_dir = os.path.dirname(os.path.abspath(__file__))

# Step 1: Run the log ingestion script
load_script = os.path.join(script_dir, "load_logs.py")
print("▶️ Running log ingestion...")
subprocess.run(["python", load_script], check=True)

# Step 2: Run the error report generator script
report_script = os.path.join(script_dir, "generate_error_report.py")
print("▶️ Generating error report...")
subprocess.run(["python", report_script], check=True)

print("✅ Pipeline executed successfully.")
