import winreg
import json

key_path = r"Software\Microsoft\Windows\CurrentVersion\Run"

current_entries = {}
report_lines = []


# Read current registry
key = winreg.OpenKey(
    winreg.HKEY_CURRENT_USER,
    key_path
)

i = 0

while True:
    try:
        name, value, regtype = winreg.EnumValue(key, i)
        current_entries[name] = value
        i += 1

    except OSError:
        break

winreg.CloseKey(key)

# Load baseline
with open("baseline/baseline.json", "r") as file:
    baseline_entries = json.load(file)

print("\n=== Registry Integrity Check ===\n")

# Check added entries
for entry in current_entries:
    if entry not in baseline_entries:
        message = f"[ADDED] {entry}"
        print(message)
        report_lines.append(message)

# Check removed entries
for entry in baseline_entries:
    if entry not in current_entries:
        message = f"[REMOVED] {entry}"
        print(message)
        report_lines.append(message)

# Check modified entries
for entry in current_entries:
    if entry in baseline_entries:
        if current_entries[entry] != baseline_entries[entry]:
            message = f"[MODIFIED] {entry}"
            print(message)
            report_lines.append(message)

with open("reports/registry_report.txt", "w") as report:

    report.write("Registry Integrity Report\n")
    report.write("========================\n\n")

    if report_lines:
        for line in report_lines:
            report.write(line + "\n")
    else:
        report.write("No changes detected.\n")

print("\nIntegrity Check Completed")