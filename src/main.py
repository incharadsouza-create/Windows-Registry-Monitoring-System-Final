import winreg
import json

key_path = r"Software\Microsoft\Windows\CurrentVersion\Run"

startup_entries = {}

try:
    key = winreg.OpenKey(
        winreg.HKEY_CURRENT_USER,
        key_path
    )

    i = 0

    while True:
        try:
            name, value, regtype = winreg.EnumValue(key, i)

            startup_entries[name] = value

            i += 1

        except OSError:
            break

    winreg.CloseKey(key)

    with open("baseline/baseline.json", "w") as file:
        json.dump(startup_entries, file, indent=4)

    print("Baseline Snapshot Created Successfully!")

except Exception as e:
    print("Error:", e)