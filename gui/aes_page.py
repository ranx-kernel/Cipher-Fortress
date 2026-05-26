# ============================================
# FILE: gui/aes_page.py
# FULL FUTURISTIC AES PAGE
# ============================================

from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QTextEdit,
    QLineEdit,
    QPushButton,
    QFrame
)

from PyQt5.QtCore import Qt

import hashlib

from utils.logger import log_event

# ============================================
# AES IMPORTS
# ============================================

from encryption.aes_cipher import (
    encrypt,
    decrypt
)

# ============================================
# AES PAGE
# ============================================

class AESPage(QWidget):

    def __init__(self):

        super().__init__()

        # ====================================
        # MAIN LAYOUT
        # ====================================

        self.main_layout = QVBoxLayout()

        self.main_layout.setContentsMargins(
            25,
            20,
            25,
            20
        )

        self.main_layout.setSpacing(18)

        self.setLayout(self.main_layout)

        # ====================================
        # TITLE
        # ====================================

        title = QLabel(
            "AES Encryption Center"
        )

        title.setStyleSheet("""

            color: #00e5ff;

            font-size: 34px;

            font-weight: bold;

            letter-spacing: 1px;
        """)

        subtitle = QLabel(
            "Secure text encryption using military-grade AES-256."
        )

        subtitle.setStyleSheet("""

            color: #7c8aa5;

            font-size: 13px;

            margin-bottom: 10px;
        """)

        self.main_layout.addWidget(title)

        self.main_layout.addWidget(subtitle)

        # ====================================
        # INPUT CARD
        # ====================================

        input_card = QFrame()

        input_card.setStyleSheet("""

            QFrame {

                background-color: #07101d;

                border: 1px solid #122033;

                border-radius: 20px;
            }

        """)

        input_layout = QVBoxLayout()

        input_layout.setContentsMargins(
            20,
            20,
            20,
            20
        )

        input_layout.setSpacing(16)

        # ====================================
        # MESSAGE INPUT
        # ====================================

        self.message_input = QTextEdit()

        self.message_input.setPlaceholderText(
            "Enter confidential message..."
        )

        self.message_input.setMinimumHeight(130)

        self.message_input.setStyleSheet("""

            QTextEdit {

                background-color: #020817;

                border: 2px solid #122033;

                border-radius: 18px;

                padding: 18px;

                color: white;

                font-size: 15px;
            }

            QTextEdit:focus {

                border: 2px solid #00e5ff;
            }

        """)

        input_layout.addWidget(
            self.message_input
        )

        # ====================================
        # PASSWORD INPUT
        # ====================================

        self.password_input = QLineEdit()

        self.password_input.setPlaceholderText(
            "Enter encryption password..."
        )

        self.password_input.setEchoMode(
            QLineEdit.Password
        )

        self.password_input.setMinimumHeight(55)

        self.password_input.setStyleSheet("""

            QLineEdit {

                background-color: #020817;

                border: 2px solid #122033;

                border-radius: 16px;

                padding-left: 18px;

                color: white;

                font-size: 14px;
            }

            QLineEdit:focus {

                border: 2px solid #8b5cf6;
            }

        """)

        input_layout.addWidget(
            self.password_input
        )

        # ====================================
        # BUTTONS
        # ====================================

        button_layout = QHBoxLayout()

        button_layout.setSpacing(15)

        # ====================================
        # BUTTON STYLE
        # ====================================

        def create_button(text, glow_color):

            btn = QPushButton(text)

            btn.setCursor(
                Qt.PointingHandCursor
            )

            btn.setMinimumHeight(58)

            btn.setStyleSheet(f"""

                QPushButton {{

                    background-color: #0b1424;

                    border: 2px solid {glow_color};

                    border-radius: 16px;

                    color: white;

                    font-size: 14px;

                    font-weight: bold;
                }}

                QPushButton:hover {{

                    background-color: {glow_color};

                    color: black;
                }}

            """)

            return btn

        # ====================================
        # BUTTONS
        # ====================================

        self.encrypt_btn = create_button(
            "Encrypt Message",
            "#00e5ff"
        )

        self.decrypt_btn = create_button(
            "Decrypt Message",
            "#00ff9d"
        )

        self.voice_btn = create_button(
            "Voice Command",
            "#8b5cf6"
        )

        self.ai_btn = create_button(
            "AI Analyze",
            "#ff4d6d"
        )

        # ====================================
        # CONNECT BUTTONS
        # ====================================

        self.encrypt_btn.clicked.connect(
            self.encrypt_message_ui
        )

        self.decrypt_btn.clicked.connect(
            self.decrypt_message_ui
        )

        self.ai_btn.clicked.connect(
            self.analyze_security
        )

        # ====================================
        # ADD BUTTONS
        # ====================================

        button_layout.addWidget(
            self.encrypt_btn
        )

        button_layout.addWidget(
            self.decrypt_btn
        )

        button_layout.addWidget(
            self.voice_btn
        )

        button_layout.addWidget(
            self.ai_btn
        )

        input_layout.addLayout(
            button_layout
        )

        input_card.setLayout(
            input_layout
        )

        self.main_layout.addWidget(
            input_card
        )

        # ====================================
        # ENCRYPTION OUTPUT
        # ====================================

        output_title = QLabel(
            "ENCRYPTION OUTPUT"
        )

        output_title.setStyleSheet("""

            color: #00e5ff;

            font-size: 18px;

            font-weight: bold;
        """)

        self.main_layout.addWidget(
            output_title
        )

        self.output_box = QTextEdit()

        self.output_box.setReadOnly(True)

        self.output_box.setMinimumHeight(120)

        self.output_box.setStyleSheet("""

            QTextEdit {

                background-color: #020817;

                border: 1px solid #122033;

                border-radius: 18px;

                padding: 20px;

                color: #7CFFB2;

                font-size: 14px;
            }

        """)

        self.main_layout.addWidget(
            self.output_box
        )

        # ====================================
        # HASH TITLE
        # ====================================

        hash_title = QLabel(
            "SHA-256 INTEGRITY HASH"
        )

        hash_title.setStyleSheet("""

            color: #8b5cf6;

            font-size: 18px;

            font-weight: bold;
        """)

        self.main_layout.addWidget(
            hash_title
        )

        self.hash_box = QTextEdit()

        self.hash_box.setReadOnly(True)

        self.hash_box.setMinimumHeight(90)

        self.hash_box.setStyleSheet("""

            QTextEdit {

                background-color: #020817;

                border: 1px solid #122033;

                border-radius: 16px;

                padding: 16px;

                color: white;

                font-size: 13px;
            }

        """)

        self.main_layout.addWidget(
            self.hash_box
        )

        # ====================================
        # AI TITLE
        # ====================================

        ai_title = QLabel(
            "AI THREAT ANALYSIS"
        )

        ai_title.setStyleSheet("""

            color: #00e5ff;

            font-size: 18px;

            font-weight: bold;
        """)

        self.main_layout.addWidget(
            ai_title
        )

        self.ai_box = QTextEdit()

        self.ai_box.setReadOnly(True)

        self.ai_box.setMinimumHeight(110)

        self.ai_box.setStyleSheet("""

            QTextEdit {

                background-color: #020817;

                border: 1px solid #122033;

                border-radius: 16px;

                padding: 18px;

                color: white;

                font-size: 14px;
            }

        """)

        self.main_layout.addWidget(
            self.ai_box
        )

    # ====================================
    # SHA-256 HASH
    # ====================================

    def generate_sha256(self, text):

        return hashlib.sha256(
            text.encode()
        ).hexdigest()

    # ====================================
    # ENCRYPT
    # ====================================

    def encrypt_message_ui(self):

        message = self.message_input.toPlainText()

        password = self.password_input.text()

        if not message or not password:

            self.output_box.setText(
                "Enter message and password."
            )

            return

        try:

            encrypted = encrypt(
                message,
                password
            )

            self.output_box.setText(
                encrypted
            )

            sha_hash = self.generate_sha256(
                encrypted
            )

            self.hash_box.setText(
                sha_hash
            )

            self.analyze_security()

        except Exception as e:

            self.output_box.setText(
                f"Encryption Error:\n{str(e)}"
            )
    log_event(
    "AES Encryption Performed"
    )
    # ====================================
    # DECRYPT
    # ====================================

    def decrypt_message_ui(self):

        encrypted_text = self.message_input.toPlainText()

        password = self.password_input.text()

        if not encrypted_text or not password:

            self.output_box.setText(
                "Enter encrypted text and password."
            )

            return

        try:

            decrypted = decrypt(
                encrypted_text,
                password
            )

            self.output_box.setText(
                decrypted
            )

        except Exception as e:

            self.output_box.setText(
                f"Decryption Error:\n{str(e)}"
            )
            log_event(
    "AES Decryption Performed"
          )

    # ====================================
    # AI SECURITY ANALYSIS
    # ====================================

    def analyze_security(self):

        password = self.password_input.text()

        score = 0

        # ====================================
        # PASSWORD CHECKS
        # ====================================

        has_upper = any(
            c.isupper()
            for c in password
        )

        has_lower = any(
            c.islower()
            for c in password
        )

        has_digit = any(
            c.isdigit()
            for c in password
        )

        has_symbol = any(
            c in "!@#$%^&*()_+-=[]{}|;:',.<>/?"
            for c in password
        )

        length = len(password)

        # ====================================
        # SCORE CALCULATION
        # ====================================

        if length >= 8:
            score += 1

        if has_upper:
            score += 1

        if has_lower:
            score += 1

        if has_digit:
            score += 1

        if has_symbol:
            score += 1

        # ====================================
        # WEAK PASSWORDS
        # ====================================

        weak_passwords = [

            "123",
            "1234",
            "12345",
            "123456",
            "password",
            "admin",
            "qwerty",
            "abc123"
        ]

        # ====================================
        # HIGH RISK
        # ====================================

        if (
            password.lower() in weak_passwords
            or length < 6
        ):

            result = """

Threat Level: HIGH RISK

Password Strength: VERY WEAK

Security Score: 10%

Critical Vulnerabilities Detected

Recommendations:
• Use minimum 8 characters
• Add uppercase letters
• Add symbols
"""

            self.ai_box.setStyleSheet("""

                QTextEdit {

                    background-color: #020817;

                    border: 2px solid #ff1744;

                    border-radius: 16px;

                    padding: 18px;

                    color: #ff4d6d;

                    font-size: 14px;
                }

            """)

        # ====================================
        # MEDIUM RISK
        # ====================================

        elif score <= 3:

            result = """

Threat Level: MEDIUM RISK

Password Strength: MODERATE

Security Score: 58%

Recommendations:
• Increase password complexity
• Add symbols
"""

            self.ai_box.setStyleSheet("""

                QTextEdit {

                    background-color: #020817;

                    border: 2px solid #ff9800;

                    border-radius: 16px;

                    padding: 18px;

                    color: #ffb74d;

                    font-size: 14px;
                }

            """)

        # ====================================
        # LOW RISK
        # ====================================

        else:

            result = """

Threat Level: LOW RISK

Password Strength: STRONG

Security Score: 96%

AES Protection Status: SECURE

No Critical Vulnerabilities Detected
"""

            self.ai_box.setStyleSheet("""

                QTextEdit {

                    background-color: #020817;

                    border: 2px solid #00e676;

                    border-radius: 16px;

                    padding: 18px;

                    color: #69f0ae;

                    font-size: 14px;
                }

            """)

        # ====================================
        # DISPLAY RESULT
        # ====================================

        self.ai_box.setText(result)