
import json
import csv
from pathlib import Path

from app.database.db import SessionLocal
from app.database.models import Event, Alert, Incident


BASE_DIR = Path(__file__).resolve().parents[2]
REPORT_DIR = BASE_DIR / "data" / "reports"


def generate_reports():
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    session = SessionLocal()

    try:
        events = session.query(Event).all()
        alerts = session.query(Alert).all()
        incidents = session.query(Incident).all()

        # Prepare report data
        report_data = {
            "project": "RDRS",
            "total_events": len(events),
            "total_alerts": len(alerts),
            "total_incidents": len(incidents),

            "events": [
                {
                    "id": e.id,
                    "event_type": e.event_type,
                    "file_path": e.file_path,
                    "timestamp": str(e.timestamp)
                }
                for e in events
            ],

            "alerts": [
                {
                    "id": a.id,
                    "message": a.message,
                    "threat_score": a.threat_score,
                    "timestamp": str(a.timestamp)
                }
                for a in alerts
            ],

            "incidents": [
                {
                    "id": i.id,
                    "description": i.description,
                    "status": i.status,
                    "timestamp": str(i.timestamp)
                }
                for i in incidents
            ]
        }

        # Generate JSON Report
        json_file = REPORT_DIR / "rdrs_report.json"

        with open(json_file, "w", encoding="utf-8") as file:
            json.dump(report_data, file, indent=4)

        # Generate CSV Report
        csv_file = REPORT_DIR / "rdrs_report.csv"

        with open(csv_file, "w", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file)

            writer.writerow([
                "Record Type",
                "ID",
                "Description",
                "File Path",
                "Threat Score",
                "Status",
                "Timestamp"
            ])

            for e in events:
                writer.writerow([
                    "EVENT", e.id, e.event_type,
                    e.file_path, "", "", str(e.timestamp)
                ])

            for a in alerts:
                writer.writerow([
                    "ALERT", a.id, a.message,
                    "", a.threat_score, "", str(a.timestamp)
                ])

            for i in incidents:
                writer.writerow([
                    "INCIDENT", i.id, i.description,
                    "", "", i.status, str(i.timestamp)
                ])

        print("Reports generated successfully!")
        print("JSON Report:", json_file)
        print("CSV Report:", csv_file)

    except Exception as error:
        print("Report generation error:", error)

    finally:
        session.close()


if __name__ == "__main__":
    generate_reports()
