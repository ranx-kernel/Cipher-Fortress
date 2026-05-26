from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QPushButton,
    QLabel,
    QTextEdit,
    QFileDialog,
    QFrame
)

from PyQt5.QtCore import Qt
from utils.logger import log_event

from encryption.file_cipher import (
    generate_key,
    save_key,
    load_key,
    encrypt_file,
    decrypt_file
)


class FilePage(QWidget):

    def __init__(self):

        super().__init__()

        self.selected_file = ""

        main_layout = QVBoxLayout()

        main_layout.setContentsMargins(25, 25, 25, 25)

        main_layout.setSpacing(20)

        self.setLayout(main_layout)

        title = QLabel(
            "File Encryption Center"
        )

        title.setStyleSheet("""

            color: #00ff9d;

            font-size: 32px;

            font-weight: bold;
        """)

        main_layout.addWidget(title)

        subtitle = QLabel(
            "Military-grade secure file protection."
        )

        subtitle.setStyleSheet("""

            color: #7c8aa5;

            font-size: 13px;
        """)

        main_layout.addWidget(subtitle)

        card = QFrame()

        card.setStyleSheet("""

            QFrame {

                background-color: #07101d;

                border: 1px solid #122033;

                border-radius: 20px;
            }

        """)

        card_layout = QVBoxLayout()

        card_layout.setContentsMargins(25, 25, 25, 25)

        card_layout.setSpacing(18)

        self.file_label = QLabel(
            "No File Selected"
        )

        self.file_label.setStyleSheet("""

            color: white;

            font-size: 15px;
        """)

        card_layout.addWidget(self.file_label)

        self.select_btn = QPushButton(
            "Select File"
        )

        self.encrypt_btn = QPushButton(
            "Encrypt File"
        )

        self.decrypt_btn = QPushButton(
            "Decrypt File"
        )

        buttons = [

            self.select_btn,
            self.encrypt_btn,
            self.decrypt_btn
        ]

        for btn in buttons:

            btn.setMinimumHeight(55)

            btn.setCursor(Qt.PointingHandCursor)

            btn.setStyleSheet("""

                QPushButton {

                    background-color: #0b1424;

                    border: 2px solid #00ff9d;

                    border-radius: 16px;

                    color: white;

                    font-size: 14px;

                    font-weight: bold;
                }

                QPushButton:hover {

                    background-color: #00ff9d;

                    color: black;
                }

            """)

            card_layout.addWidget(btn)

        self.output_box = QTextEdit()

        self.output_box.setReadOnly(True)

        self.output_box.setMinimumHeight(220)

        self.output_box.setStyleSheet("""

            QTextEdit {

                background-color: black;

                border: 2px solid #00ff9d;

                border-radius: 18px;

                color: #00ff9d;

                padding: 18px;

                font-family: Consolas;

                font-size: 14px;
            }

        """)

        card_layout.addWidget(self.output_box)

        card.setLayout(card_layout)

        main_layout.addWidget(card)

        self.select_btn.clicked.connect(
            self.select_file
        )

        self.encrypt_btn.clicked.connect(
            self.encrypt_selected_file
        )

        self.decrypt_btn.clicked.connect(
            self.decrypt_selected_file
        )

    def select_file(self):

        file_path, _ = QFileDialog.getOpenFileName()

        if file_path:

            self.selected_file = file_path

            self.file_label.setText(
                f"Selected File:\n{file_path}"
            )

    def encrypt_selected_file(self):

        if not self.selected_file:

            self.output_box.setText(
                "No file selected."
            )

            return

        try:

            key = generate_key()

            save_key(key)

            encrypted_path = encrypt_file(
                self.selected_file,
                key
            )

            self.output_box.setText(f"""

FILE ENCRYPTED SUCCESSFULLY
                                    
log_event(
    "File Encrypted Successfully"
)

Encrypted File:
{encrypted_path}

Encryption Key Saved:
secret.key

STATUS:
MILITARY-GRADE ENCRYPTION ACTIVE
""")

        except Exception as e:

            self.output_box.setText(
                str(e)
            )

    def decrypt_selected_file(self):

        if not self.selected_file:

            self.output_box.setText(
                "No encrypted file selected."
            )

            return

        try:

            key = load_key()

            decrypted_path = decrypt_file(
                self.selected_file,
                key
            )

            self.output_box.setText(f"""

FILE DECRYPTED SUCCESSFULLY
log_event(
    "File Decrypted Successfully"
)

Decrypted File:
{decrypted_path}

STATUS:
FILE RESTORED SECURELY
""")

        except Exception as e:

            self.output_box.setText(
                str(e)
            )