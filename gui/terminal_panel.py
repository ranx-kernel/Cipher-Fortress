from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QTextEdit
)

from PyQt5.QtCore import (
    QTimer
)


class TerminalPanel(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        # =====================================
        # TITLE
        # =====================================

        title = QLabel(
            "⚡ Live Security Terminal"
        )

        title.setStyleSheet("""
            color: cyan;
            font-size: 18px;
            font-weight: bold;
            padding: 10px;
        """)

        # =====================================
        # TERMINAL
        # =====================================

        self.terminal = QTextEdit()

        self.terminal.setReadOnly(True)

        self.terminal.setStyleSheet("""
            background-color: black;
            color: #00ff66;
            border: 2px solid cyan;
            border-radius: 15px;
            padding: 12px;
            font-size: 15px;
            font-family: Consolas;
        """)

        # =====================================
        # LAYOUT
        # =====================================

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

        self.timer.start(2000)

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

        except:

            self.terminal.setText(
                "No logs available."
            )