import re


# =====================================
# COMMON PASSWORDS
# =====================================

COMMON_PASSWORDS = [
    "123456",
    "password",
    "admin",
    "qwerty",
    "abc123"
]


# =====================================
# PASSWORD ANALYZER
# =====================================

def analyze_password(password):

    password = password.strip()

    score = 0

    feedback = []

    # =====================================
    # EMPTY PASSWORD
    # =====================================

    if not password:

        return {
            "score": 0,
            "level": "NO PASSWORD ❌",
            "feedback": [
                "Enter a password"
            ]
        }

    # =====================================
    # COMMON PASSWORD CHECK
    # =====================================

    if password.lower() in COMMON_PASSWORDS:

        return {
            "score": 0,
            "level": "CRITICAL RISK ❌",
            "feedback": [
                "Common password detected"
            ]
        }

    # =====================================
    # LENGTH CHECK
    # =====================================

    if len(password) >= 12:

        score += 30

    else:

        feedback.append(
            "Password should be at least 12 characters"
        )

    # =====================================
    # UPPERCASE CHECK
    # =====================================

    if re.search(r"[A-Z]", password):

        score += 20

    else:

        feedback.append(
            "Add uppercase letters"
        )

    # =====================================
    # LOWERCASE CHECK
    # =====================================

    if re.search(r"[a-z]", password):

        score += 20

    else:

        feedback.append(
            "Add lowercase letters"
        )

    # =====================================
    # NUMBER CHECK
    # =====================================

    if re.search(r"\d", password):

        score += 15

    else:

        feedback.append(
            "Add numbers"
        )

    # =====================================
    # SPECIAL CHARACTER CHECK
    # =====================================

    if re.search(
        r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>\/?]",
        password
    ):

        score += 15

    else:

        feedback.append(
            "Add special characters"
        )

    # =====================================
    # DETERMINE RISK LEVEL
    # =====================================

    if score >= 80:

        level = "LOW RISK ✅"

    elif score >= 50:

        level = "MEDIUM RISK ⚠"

    else:

        level = "HIGH RISK ❌"

    return {
        "score": score,
        "level": level,
        "feedback": feedback
    }