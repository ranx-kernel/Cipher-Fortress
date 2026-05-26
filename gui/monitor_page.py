from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QTextEdit
)

from PyQt5.QtCore import QTimer


class MonitorPage(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        # =====================================
        # TITLE
        # =====================================

        title = QLabel(
            "Live Activity Monitor"
        )

        title.setStyleSheet("""
            font-size: 30px;
            font-weight: bold;
            color: cyan;
            margin-bottom: 15px;
        """)

        # =====================================
        # TERMINAL WINDOW
        # =====================================

        self.terminal = QTextEdit()

        self.terminal.setReadOnly(True)

        self.terminal.setStyleSheet("""
            background-color: black;
            color: #00ff66;
            border: 2px solid cyan;
            border-radius: 12px;
            font-family: Consolas;
            font-size: 14px;
            padding: 12px;
        """)

        layout.addWidget(title)

        layout.addWidget(self.terminal)

        self.setLayout(layout)

        # =====================================
        # TIMER
        # =====================================

        self.timer = QTimer()

        self.timer.timeout.connect(
            self.load_logs
        )

        # Refresh every 1 second
        self.timer.start(1000)

        # Initial load
        self.load_logs()

    # =====================================
    # LOAD LOGS
    # =====================================

    def load_logs(self):

        try:

            with open(
                "logs/audit.log",
                "r"
            ) as file:

                logs = file.read()

                self.terminal.setText(
                    logs
                )

                # Auto-scroll to bottom
                cursor = self.terminal.textCursor()

                cursor.movePosition(
                    cursor.End
                )

                self.terminal.setTextCursor(
                    cursor
                )

        except FileNotFoundError:

            self.terminal.setText(
                "No activity logs found."
            )