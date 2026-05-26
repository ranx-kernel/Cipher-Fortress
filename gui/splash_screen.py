from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QProgressBar
)

from PyQt5.QtCore import (
    Qt,
    QTimer
)

from PyQt5.QtGui import (
    QFont
)


class SplashScreen(QWidget):

    def __init__(self, open_dashboard):

        super().__init__()

        self.open_dashboard = open_dashboard

        self.setWindowTitle(
            "Cipher Fortress"
        )

        self.setGeometry(
            500,
            250,
            650,
            400
        )

        self.setStyleSheet("""

            QWidget {

                background-color: #0d1117;

                color: white;
            }

            QLabel {

                color: cyan;
            }

            QProgressBar {

                border: 2px solid #30363d;

                border-radius: 10px;

                text-align: center;

                height: 30px;

                background-color: #161b22;

                color: white;
            }

            QProgressBar::chunk {

                background-color: cyan;

                border-radius: 8px;
            }

        """)

        # =====================================
        # LAYOUT
        # =====================================

        layout = QVBoxLayout()

        layout.setAlignment(
            Qt.AlignCenter
        )

        layout.setSpacing(25)

        # =====================================
        # TITLE
        # =====================================

        title = QLabel(
            "CIPHER FORTRESS"
        )

        title.setFont(
            QFont(
                "Segoe UI",
                28,
                QFont.Bold
            )
        )

        title.setAlignment(
            Qt.AlignCenter
        )

        # =====================================
        # STATUS LABEL
        # =====================================

        self.status = QLabel(
            "Initializing Security Modules..."
        )

        self.status.setFont(
            QFont(
                "Segoe UI",
                14
            )
        )

        self.status.setAlignment(
            Qt.AlignCenter
        )

        # =====================================
        # PROGRESS BAR
        # =====================================

        self.progress = QProgressBar()

        self.progress.setMaximum(
            100
        )

        self.progress.setValue(0)

        # =====================================
        # ADD TO LAYOUT
        # =====================================

        layout.addWidget(title)

        layout.addWidget(self.status)

        layout.addWidget(self.progress)

        self.setLayout(layout)

        # =====================================
        # TIMER
        # =====================================

        self.timer = QTimer()

        self.timer.timeout.connect(
            self.update_progress
        )

        self.timer.start(50)

        self.counter = 0

    # =====================================
    # UPDATE PROGRESS
    # =====================================

    def update_progress(self):

        self.counter += 1

        self.progress.setValue(
            self.counter
        )

        # =====================================
        # STATUS CHANGES
        # =====================================

        if self.counter == 20:

            self.status.setText(
                "Loading Encryption Engine..."
            )

        elif self.counter == 40:

            self.status.setText(
                "Connecting AI Threat Detection..."
            )

        elif self.counter == 60:

            self.status.setText(
                "Verifying Secure Modules..."
            )

        elif self.counter == 80:

            self.status.setText(
                "Launching Dashboard..."
            )

        elif self.counter >= 100:

            self.timer.stop()

            self.open_dashboard()

            self.close()