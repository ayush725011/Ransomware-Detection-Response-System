from pathlib import Path
from fastapi.responses import FileResponse
from fastapi import FastAPI
from app.database.db import SessionLocal
from app.database.models import Event, Alert, Incident

app = FastAPI(
    title="RDRS API",
    description="Ransomware Detection and Response System",
    version="1.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to RDRS API",
        "status": "Running"
    }


@app.get("/health")
def health():
    return {
        "status": "Healthy",
        "project": "RDRS"
    }


@app.get("/events")
def get_events():
    session = SessionLocal()
    try:
        events = session.query(Event).order_by(Event.id.desc()).limit(50).all()

        return [
            {
                "id": event.id,
                "event_type": event.event_type,
                "file_path": event.file_path,
                "timestamp": str(event.timestamp)
            }
            for event in events
        ]
    finally:
        session.close()


@app.get("/alerts")
def get_alerts():
    session = SessionLocal()
    try:
        alerts = session.query(Alert).order_by(Alert.id.desc()).all()

        return [
            {
                "id": alert.id,
                "message": alert.message,
                "threat_score": alert.threat_score,
                "timestamp": str(alert.timestamp)
            }
            for alert in alerts
        ]
    finally:
        session.close()


@app.get("/incidents")
def get_incidents():
    session = SessionLocal()
    try:
        incidents = session.query(Incident).order_by(Incident.id.desc()).all()

        return [
            {
                "id": incident.id,
                "description": incident.description,
                "status": incident.status,
                "timestamp": str(incident.timestamp)
            }
            for incident in incidents
        ]
    finally:
        session.close()
@app.get("/dashboard")
def dashboard():
    html_file = (
        Path(__file__).resolve().parents[1]
        / "dashboard"
        / "index.html"
    )
    return FileResponse(html_file)