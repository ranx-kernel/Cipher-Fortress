from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QTextEdit,
    QPushButton
)

from PyQt5.QtCore import Qt

import os


class LogsPage(QWidget):

    def __init__(self):

        super().__init__()

        layout = QVBoxLayout()

        layout.setContentsMargins(25,25,25,25)

        layout.setSpacing(20)

        self.setLayout(layout)

        title = QLabel(
            "Audit Security Logs"
        )

        title.setStyleSheet("""

            color: #facc15;

            font-size: 32px;

            font-weight: bold;
        """)

        layout.addWidget(title)

        self.logs_box = QTextEdit()

        self.logs_box.setReadOnly(True)

        self.logs_box.setStyleSheet("""

            QTextEdit {

                background-color: black;

                border: 2px solid #facc15;

                border-radius: 18px;

                color: #00ff66;

                padding: 18px;

                font-family: Consolas;

                font-size: 14px;
            }

        """)

        layout.addWidget(self.logs_box)

        self.refresh_btn = QPushButton(
            "Refresh Logs"
        )

        self.refresh_btn.setMinimumHeight(55)

        self.refresh_btn.setCursor(
            Qt.PointingHandCursor
        )

        self.refresh_btn.setStyleSheet("""

            QPushButton {

                background-color: #0b1424;

                border: 2px solid #facc15;

                border-radius: 16px;

                color: white;

                font-size: 14px;

                font-weight: bold;
            }

            QPushButton:hover {

                background-color: #facc15;

                color: black;
            }

        """)

        layout.addWidget(self.refresh_btn)

        self.refresh_btn.clicked.connect(
            self.load_logs
        )

        self.load_logs()

    def load_logs(self):

        log_path = "logs/audit.log"

        if not os.path.exists(log_path):

            self.logs_box.setText(
                "No audit logs found."
            )

            return

        with open(log_path, "r") as file:

            logs = file.read()

        self.logs_box.setText(logs)