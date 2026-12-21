# Sample log lines stored in a list
logs = [
    "INFO: System started successfully",
    "WARNING: Low disk space remaining",
    "ERROR: Database failed to connect",
    "ERROR: Network timeout occurred",
    "INFO: User logged in"
]

# Initialize counters
info_count = 0
warning_count = 0
error_count = 0

# Analyze log entries
for line in logs:
    if "INFO" in line:
        info_count = info_count + 1
    elif "WARNING" in line:
        warning_count = warning_count + 1
    elif "ERROR" in line:
        error_count = error_count + 1

# Print summary
print("--- Log File Analysis Summary ---")
print("Total INFO logs :", info_count)
print("Total WARNING logs:", warning_count)
print("Total ERROR logs :", error_count)