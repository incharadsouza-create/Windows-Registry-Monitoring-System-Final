import winreg
from datetime import datetime

suspicious_keywords = [
    "temp",
    "appdata",
    "powershell",
    "cmd",
    "script"
]

key_path = r"Software\Microsoft\Windows\CurrentVersion\Run"

key = winreg.OpenKey(
    winreg.HKEY_CURRENT_USER,
    key_path
)

print("=== Suspicious Startup Detection ===\n")

i = 0

while True:
    try:
        name, value, regtype = winreg.EnumValue(key, i)

        value_lower = value.lower()

        for keyword in suspicious_keywords:
            if keyword in value_lower:
                alert_message = f"[ALERT] Suspicious Entry: {name}"

                print(alert_message)
                print(f"Path: {value}\n")

                with open("logs/alert_log.txt", "a") as file:
                    file.write(
                    f"{datetime.now()} - {alert_message}\n"
                    )
        i += 1

    except OSError:
        break

winreg.CloseKey(key)

print("Scan Completed")