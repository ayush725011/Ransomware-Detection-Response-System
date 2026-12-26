import psutil
from app.core.logger import get_logger
from app.database.db import SessionLocal
from app.database.models import Process

logger = get_logger()


def monitor_processes():
    session = SessionLocal()

    try:
        for proc in psutil.process_iter(
            ["pid", "name", "cpu_percent"]
        ):
            try:
                info = proc.info

                process = Process(
                    process_name=info["name"] or "Unknown",
                    process_id=info["pid"],
                    cpu_percent=int(info["cpu_percent"] or 0)
                )

                session.add(process)

            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue

        session.commit()

        print("Process information saved successfully!")
        logger.info("Process monitoring completed.")

    except Exception as error:
        session.rollback()
        logger.error(f"Process monitoring error: {error}")
        print("Error:", error)

    finally:
        session.close()


if __name__ == "__main__":
    monitor_processes()