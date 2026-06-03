# Windows Registry Monitoring System

## Overview
A Python-based cybersecurity tool that monitors Windows Registry changes, detects unauthorized modifications, identifies suspicious startup entries, and performs integrity verification using baseline comparison.

## Features
- Registry Baseline Creation
- Registry Integrity Verification
- Suspicious Startup Entry Detection
- Logging of Registry Events
- Automated Report Generation

## Technologies Used
- Python
- Windows Registry (winreg)
- JSON
- Git & GitHub

## Project Structure

Windows-Registry-Monitoring-System-Final/
│

├── baseline/
│   └── baseline.json
│
├── logs/
│   └── registry_log.txt
│
├── reports/
│   └── registry_report.txt
│
├── screenshots/
│
├── src/
│   ├── main.py
│   ├── integrity_checker.py
│   ├── suspicious_detector.py
│   └── logger.py
│
└── README.md

## How to Run

### Create Baseline Snapshot
```bash
python src/main.py
```

### Perform Integrity Check
```bash
python src/integrity_checker.py
```

### Detect Suspicious Startup Entries
```bash
python src/suspicious_detector.py
```

## Output
- Creates a registry baseline snapshot
- Detects added, removed, and modified registry entries
- Identifies suspicious startup programs
- Generates logs and integrity reports

## Author
Inchara Dsouza
