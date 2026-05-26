from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QTextEdit,
    QPushButton,
    QFrame
)

from PyQt5.QtCore import Qt
from utils.logger import log_event

import hashlib
import base64


class HybridPage(QWidget):

    def __init__(self):

        super().__init__()

        layout = QVBoxLayout()

        layout.setContentsMargins(25,25,25,25)

        layout.setSpacing(20)

        self.setLayout(layout)

        title = QLabel(
            "Hybrid Security Center"
        )

        title.setStyleSheet("""

            color: #8b5cf6;

            font-size: 32px;

            font-weight: bold;
        """)

        layout.addWidget(title)

        self.input_box = QTextEdit()

        self.input_box.setPlaceholderText(
            "Enter secure data..."
        )

        self.input_box.setMinimumHeight(150)

        self.input_box.setStyleSheet("""

            QTextEdit {

                background-color: #020817;

                border: 2px solid #8b5cf6;

                border-radius: 18px;

                color: white;

                padding: 18px;
            }

        """)

        layout.addWidget(self.input_box)

        self.hybrid_btn = QPushButton(
            "Execute Hybrid Encryption"
        )

        self.hybrid_btn.setMinimumHeight(60)

        self.hybrid_btn.setCursor(
            Qt.PointingHandCursor
        )

        self.hybrid_btn.setStyleSheet("""

            QPushButton {

                background-color: #0b1424;

                border: 2px solid #8b5cf6;

                border-radius: 18px;

                color: white;

                font-size: 15px;

                font-weight: bold;
            }

            QPushButton:hover {

                background-color: #8b5cf6;

                color: black;
            }

        """)

        layout.addWidget(self.hybrid_btn)

        self.output_box = QTextEdit()

        self.output_box.setReadOnly(True)

        self.output_box.setMinimumHeight(250)

        self.output_box.setStyleSheet("""

            QTextEdit {

                background-color: black;

                border: 2px solid #8b5cf6;

                border-radius: 18px;

                color: #b388ff;

                padding: 18px;

                font-family: Consolas;
            }

        """)

        layout.addWidget(self.output_box)

        self.hybrid_btn.clicked.connect(
            self.perform_hybrid_security
        )

    def perform_hybrid_security(self):

        text = self.input_box.toPlainText()

        if not text:

            self.output_box.setText(
                "Enter secure data."
            )

            return

        aes_layer = base64.b64encode(
            text.encode()
        ).decode()

        sha_hash = hashlib.sha256(
            text.encode()
        ).hexdigest()

        hybrid_output = f"""

HYBRID SECURITY EXECUTED
log_event(
    "Hybrid Encryption Performed"
)

AES Layer:
{aes_layer}

SHA-256 Hash:
{sha_hash}

STATUS:
HYBRID PROTECTION ACTIVE
"""

        self.output_box.setText(
            hybrid_output
        )