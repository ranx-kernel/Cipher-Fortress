# =========================================================
# FILE: utils/logger.py
# REAL SECURITY LOGGER
# =========================================================

from datetime import datetime

import os


LOG_FOLDER = "logs"

LOG_FILE = "logs/audit.log"


# =========================================================
# CREATE LOG FOLDER
# =========================================================

if not os.path.exists(LOG_FOLDER):

    os.makedirs(LOG_FOLDER)


# =========================================================
# WRITE LOG EVENT
# =========================================================

def log_event(event):

    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    message = f"[{timestamp}] {event}\n"

    with open(LOG_FILE, "a") as file:

        file.write(message)