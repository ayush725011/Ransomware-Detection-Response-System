
from app.database.db import SessionLocal
from app.database.models import Alert, Incident
from app.core.logger import get_logger

logger = get_logger()


def create_alert_and_incident(score, level):
    session = SessionLocal()

    try:
        if score >= 40:
            alert = Alert(
                message=f"Suspicious activity detected! Threat level: {level}",
                threat_score=score
            )

            session.add(alert)
            print("Alert created successfully!")
            logger.warning(f"Alert created. Score: {score}")

        if score >= 70:
            incident = Incident(
                description=f"Critical suspicious activity detected. Score: {score}",
                status="OPEN"
            )

            session.add(incident)
            print("Incident created successfully!")
            logger.warning(f"Incident created. Score: {score}")

        session.commit()

        if score < 40:
            print("No alert required. System is NORMAL.")

    except Exception as error:
        session.rollback()
        print("Response error:", error)
        logger.error(f"Response error: {error}")

    finally:
        session.close()


if __name__ == "__main__":
    create_alert_and_incident(95, "CRITICAL")

