from pathlib import Path
import yaml

# Project root directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Configuration file path
CONFIG_FILE = BASE_DIR / "config.yaml"


def load_config():
    """Load settings from config.yaml."""

    if not CONFIG_FILE.exists():
        raise FileNotFoundError(
            f"Configuration file not found: {CONFIG_FILE}"
        )

    with open(CONFIG_FILE, "r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    if not isinstance(config, dict):
        raise ValueError("Invalid or empty configuration file")

    return config


if __name__ == "__main__":
    settings = load_config()

    print("RDRS Configuration Loaded Successfully!")
    print("Monitoring folders:", settings["monitor"]["folders"])
    print("Entropy threshold:", settings["detection"]["entropy_threshold"])
    print("Simulation mode:", settings["response"]["simulation_mode"])