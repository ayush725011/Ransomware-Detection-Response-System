from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from app.core.logger import get_logger
from app.database.db import SessionLocal, init_db
from app.database.models import Event
import time

logger = get_logger()

BASE_DIR = Path(__file__).resolve().parents[2]
WATCH_FOLDER = BASE_DIR / "data" / "sandbox"


class RDRSFileHandler(FileSystemEventHandler):

    def save_event(self, event_type, file_path):
        session = SessionLocal()

        try:
            new_event = Event(
                event_type=event_type,
                file_path=str(file_path)
            )

            session.add(new_event)
            session.commit()

            logger.info(f"{event_type}: {file_path}")
            print(f"{event_type}: {file_path}")
            print("Event saved to database.")

        except Exception as error:
            session.rollback()
            logger.error(f"Database error: {error}")
            print(f"Database error: {error}")

        finally:
            session.close()

    def on_created(self, event):
        if not event.is_directory:
            self.save_event("CREATED", event.src_path)

    def on_modified(self, event):
        if not event.is_directory:
            self.save_event("MODIFIED", event.src_path)

    def on_deleted(self, event):
        if not event.is_directory:
            self.save_event("DELETED", event.src_path)

    def on_moved(self, event):
        if not event.is_directory:
            self.save_event("RENAMED", event.dest_path)


def start_monitoring():
    init_db()
    WATCH_FOLDER.mkdir(parents=True, exist_ok=True)

    observer = Observer()
    observer.schedule(
        RDRSFileHandler(),
        str(WATCH_FOLDER),
        recursive=True
    )

    observer.start()

    logger.info(f"RDRS monitoring started: {WATCH_FOLDER}")
    print(f"RDRS monitoring started: {WATCH_FOLDER}")
    print("Press Ctrl+C to stop monitoring.")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print("RDRS monitoring stopped.")

    observer.join()


if __name__ == "__main__":
    start_monitoring()
    