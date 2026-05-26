FAILED_ATTEMPTS = 0


def register_failed_attempt():

    global FAILED_ATTEMPTS

    FAILED_ATTEMPTS += 1

    if FAILED_ATTEMPTS >= 3:

        return (
            "🚨 Brute-force attack suspected"
        )

    return (
        f"Failed Attempts: {FAILED_ATTEMPTS}"
    )


def reset_attempts():

    global FAILED_ATTEMPTS

    FAILED_ATTEMPTS = 0