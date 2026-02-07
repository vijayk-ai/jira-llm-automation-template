"""
Daily backup script (stdlib only, no schedule). Runs backup once per run.
"""
import os
import logging
import subprocess
from datetime import datetime

LOG_FILE = "backup_log.log"
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)


def backup():
    """Perform the backup and log the result. Idempotent and safe."""
    try:
        # Use dir next to this script (writable, no root access needed)
        base = os.path.dirname(os.path.abspath(__file__))
        source_directory = os.path.join(base, "source")
        backup_directory = os.path.join(base, "backup")
        os.makedirs(backup_directory, exist_ok=True)
        os.makedirs(source_directory, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_file = os.path.join(backup_directory, f"backup_{timestamp}.tar.gz")

        if os.path.isdir(source_directory):
            subprocess.run(["tar", "-czf", backup_file, source_directory], check=True)
            logging.info(f"Backup successful: {backup_file}")
            print(f"Backup successful: {backup_file}")
        else:
            logging.warning(f"Source not found: {source_directory} (skipping tar)")
            print(f"Source not found. Logged to {LOG_FILE}")

    except subprocess.CalledProcessError as e:
        logging.error(f"Backup failed: {e}")
        print(f"Backup failed: {e}")
    except Exception as e:
        logging.error(f"Unexpected error: {e}")
        print(f"Error: {e}")


if __name__ == "__main__":
    backup()
