def monitor_encryption_usage(password):

    warnings = []

    # =====================================
    # SHORT PASSWORD
    # =====================================

    if len(password) < 8:

        warnings.append(
            "Weak encryption password"
        )

    # =====================================
    # NO SPECIAL CHAR
    # =====================================

    special = any(
        c in "!@#$%^&*()"
        for c in password
    )

    if not special:

        warnings.append(
            "No special characters detected"
        )

    if warnings:

        return warnings

    return [
        "Encryption usage secure"
    ]