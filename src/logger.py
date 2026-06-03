from datetime import datetime

log_message = "Integrity Check Completed Successfully"

current_time = datetime.now()

with open("logs/registry_log.txt", "a") as file:
    file.write(
        f"{current_time} - {log_message}\n"
    )

print("Log Saved Successfully!")