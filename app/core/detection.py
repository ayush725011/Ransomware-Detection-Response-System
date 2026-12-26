
from datetime import datetime, timedelta, timezone

from app.database.db import SessionLocal
from app.database.models import Event
from app.core.scoring import calculate_threat_score, get_threat_level
from app.core.config import load_config


def run_detection():
    session = SessionLocal()

    try:
        config = load_config()

        # Read the configured time window
        window_seconds = config["detection"]["sliding_window_seconds"]
        cutoff_time = datetime.now(timezone.utc) - timedelta(
            seconds=window_seconds
        )

        # Fetch recent file events
        recent_events = (
            session.query(Event)
            .filter(Event.timestamp >= cutoff_time)
            .all()
        )

        modified_count = sum(
            1 for event in recent_events
            if event.event_type == "MODIFIED"
        )

        renamed_count = sum(
            1 for event in recent_events
            if event.event_type == "RENAMED"
        )

        modified_threshold = config["detection"]["modified_files_threshold"]
        rename_threshold = config["detection"]["rename_threshold"]

        rapid_encryption = modified_count >= modified_threshold
        mass_rename = renamed_count >= rename_threshold

        score = calculate_threat_score(
            rapid_encryption=rapid_encryption,
            mass_rename=mass_rename
        )

        level = get_threat_level(score)

        print("RDRS Detection Engine")
        print("--------------------")
        print("Recent events:", len(recent_events))
        print("Modified files:", modified_count)
        print("Renamed files:", renamed_count)
        print("Threat Score:", score)
        print("Threat Level:", level)

        return score, level

    except Exception as error:
        print("Detection error:", error)
        return None, "ERROR"

    finally:
        session.close()


if __name__ == "__main__":
    run_detection()

