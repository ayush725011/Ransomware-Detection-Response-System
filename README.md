# Ransomware Detection & Response System (RDRS)

## 1. Project Overview

The Ransomware Detection & Response System (RDRS) is a Python-based defensive cybersecurity application designed to monitor file-system activities and identify suspicious behavior that may indicate ransomware activity.

The system monitors files inside a configured sandbox folder, analyzes file entropy, tracks process information, calculates threat scores, and generates security alerts and incident records.

## 2. Project Objectives

- Monitor file activities such as creation, modification, deletion, and renaming.
- Detect suspicious file behavior using Shannon entropy analysis.
- Monitor running process information.
- Calculate threat scores based on suspicious activities.
- Store events, alerts, and incidents in an SQLite database.
- Provide a REST API and web dashboard.
- Generate JSON and CSV reports.

## 3. Technologies Used

- Python 3.12
- FastAPI
- SQLAlchemy
- SQLite
- Watchdog
- psutil
- PyYAML
- Loguru
- HTML, CSS, JavaScript
- Pytest

## 4. Project Features

1. File System Monitoring
2. Shannon Entropy Detection
3. Process Information Monitoring
4. Threat Scoring System
5. Security Alerts and Incident Management
6. Simulation-Based Quarantine
7. REST API
8. Web Dashboard
9. JSON and CSV Report Generation
10. Automated Testing

## 5. Project Structure

```text
rdrs/
├── app/
│   ├── api/
│   ├── core/
│   ├── dashboard/
│   ├── database/
│   ├── detectors/
│   └── reports/
├── data/
│   ├── sandbox/
│   ├── quarantine/
│   └── reports/
├── logs/
├── tests/
├── config.yaml
├── requirements.txt
└── README.md
```

## 6. Installation

Make sure Python 3.12 is installed.

Clone the repository:

```bash
git clone https://github.com/ayush725011/Ransomware-Detection-Response-System.git
cd Ransomware-Detection-Response-System
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 7. Running the Application

Start the FastAPI server:

```bash
python -m uvicorn app.api.routes:app --reload
```

Open these URLs in your browser:

- API Home: http://127.0.0.1:8000/
- Health Check: http://127.0.0.1:8000/health
- Events: http://127.0.0.1:8000/events
- Alerts: http://127.0.0.1:8000/alerts
- Incidents: http://127.0.0.1:8000/incidents
- Dashboard: http://127.0.0.1:8000/dashboard

## 8. Generate Reports

Run:

```bash
python -m app.reports.generator
```

Generated reports:

- `data/reports/rdrs_report.json`
- `data/reports/rdrs_report.csv`

## 9. Run Automated Tests

Execute:

```bash
python -m pytest -v
```

Current test result: **8 tests passed.**

## 10. Safety and Responsible Use

- This is a defensive detection-only project.
- Testing must be performed only inside the designated sandbox folder.
- Never use real ransomware or malware.
- Simulation mode must remain enabled.
- Original files must be preserved during quarantine simulation.
- Do not terminate processes or modify another person's files.

## 11. Current Implementation Notes

- File-system monitoring records sandbox file events.
- Entropy analysis and threat scoring have automated tests.
- Process information is stored in the database.
- Alerts, incidents, and quarantine simulation have been tested.
- Dashboard displays stored security information.
- JSON and CSV reports are generated from database records.

## 12. Future Improvements

- Integrate additional entropy and process-based detection signals.
- Improve real-time detection and automatic alert integration.
- Enhance dashboard monitoring.
- Add more automated integration tests.
- Add Docker deployment support.

## 13. Conclusion

The RDRS project demonstrates how Python-based cybersecurity techniques can be used to monitor file-system activities, identify suspicious behavior, calculate threat scores, manage security incidents, and generate reports.

The project provides a foundation for learning defensive cybersecurity and ransomware detection concepts.

---

**Project:** Ransomware Detection & Response System (RDRS)  
**Version:** 1.0  
**Purpose:** Defensive Cybersecurity Internship Project
