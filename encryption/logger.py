from datetime import datetime


LOG_FILE = "logs/audit.log"


def write_log(action):

    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    log_entry = (
        f"[{timestamp}] {action}\n"
    )

    with open(
        LOG_FILE,
        "a"
    ) as file:

        file.write(log_entry)