import os


# =====================================
# FILE ANALYZER
# =====================================

SUSPICIOUS_EXTENSIONS = [
    ".exe",
    ".bat",
    ".vbs",
    ".ps1"
]


def analyze_file(filepath):

    _, extension = os.path.splitext(
        filepath
    )

    extension = extension.lower()

    if extension in SUSPICIOUS_EXTENSIONS:

        return (
            "⚠ Suspicious executable file detected"
        )

    size = os.path.getsize(
        filepath
    )

    if size > 50_000_000:

        return (
            "⚠ Large file anomaly detected"
        )

    return (
        "✅ File appears safe"
    )