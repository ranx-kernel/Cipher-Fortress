from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)

from reportlab.lib.pagesizes import (
    letter
)

from datetime import datetime

import os


def generate_pdf_report():

    # =====================================
    # CREATE REPORTS FOLDER
    # =====================================

    os.makedirs(
        "reports",
        exist_ok=True
    )

    # =====================================
    # TIMESTAMPED FILE NAME
    # =====================================

    timestamp = datetime.now().strftime(
        "%Y-%m-%d_%H-%M-%S"
    )

    pdf_path = (
        f"reports/security_report_{timestamp}.pdf"
    )

    # =====================================
    # PDF DOCUMENT
    # =====================================

    pdf = SimpleDocTemplate(
        pdf_path,
        pagesize=letter
    )

    styles = getSampleStyleSheet()

    content = []

    # =====================================
    # TITLE
    # =====================================

    title = Paragraph(
        "<b>Cipher Fortress Security Report</b>",
        styles["Title"]
    )

    content.append(title)

    content.append(
        Spacer(1, 20)
    )

    # =====================================
    # DATE
    # =====================================

    date = Paragraph(
        f"Generated: {datetime.now()}",
        styles["Normal"]
    )

    content.append(date)

    content.append(
        Spacer(1, 20)
    )

    # =====================================
    # SYSTEM STATUS
    # =====================================

    status = Paragraph(
        "<b>Status:</b> System Secure & Operational",
        styles["Heading2"]
    )

    content.append(status)

    content.append(
        Spacer(1, 20)
    )

    # =====================================
    # LOGS TITLE
    # =====================================

    logs_title = Paragraph(
        "<b>Security Audit Logs</b>",
        styles["Heading2"]
    )

    content.append(logs_title)

    content.append(
        Spacer(1, 15)
    )

    # =====================================
    # LOAD LOGS
    # =====================================

    try:

        with open(
            "logs/audit.log",
            "r"
        ) as file:

            logs = file.readlines()

    except:

        logs = [
            "No logs available."
        ]

    # =====================================
    # ADD LOGS
    # =====================================

    for log in logs:

        paragraph = Paragraph(
            log,
            styles["BodyText"]
        )

        content.append(paragraph)

        content.append(
            Spacer(1, 8)
        )

    # =====================================
    # FOOTER
    # =====================================

    footer = Paragraph(
        "<br/><br/><b>Cipher Fortress Enterprise Security Suite</b>",
        styles["Normal"]
    )

    content.append(footer)

    # =====================================
    # BUILD PDF
    # =====================================

    pdf.build(content)

    return pdf_path