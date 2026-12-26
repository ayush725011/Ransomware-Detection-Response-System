
from pathlib import Path
import shutil

from app.core.config import load_config
from app.core.logger import get_logger

logger = get_logger()

BASE_DIR = Path(__file__).resolve().parents[2]
SANDBOX_DIR = (BASE_DIR / "data" / "sandbox").resolve()


def quarantine_file(file_path):
    config = load_config()

    # Simulation mode must be ON
    if not config["response"]["simulation_mode"]:
        print("Quarantine blocked: Simulation Mode is OFF.")
        return False

    source = Path(file_path).resolve()
    quarantine_dir = (
        BASE_DIR / config["response"]["quarantine_folder"]
    ).resolve()

    # Only allow files inside our sandbox
    if not source.is_relative_to(SANDBOX_DIR):
        print("Blocked: Only sandbox files are allowed.")
        return False

    if not source.is_file():
        print("Test file not found.")
        return False

    quarantine_dir.mkdir(parents=True, exist_ok=True)

    destination = quarantine_dir / source.name

    if destination.exists():
        print("A quarantine copy already exists.")
        return False

    shutil.copy2(source, destination)

    print("Simulation successful!")
    print("Original file preserved:", source.exists())
    print("Quarantine copy created:", destination.exists())

    logger.info(f"Quarantine simulation completed: {source}")

    return True


if __name__ == "__main__":
    test_file = SANDBOX_DIR / "quarantine_test.txt"

    test_file.write_text(
        "This is a harmless RDRS quarantine test file.",
        encoding="utf-8"
    )

    quarantine_file(test_file)

