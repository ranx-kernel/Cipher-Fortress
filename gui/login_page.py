import os

from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QMessageBox,
    QFrame
)

from PyQt5.QtCore import Qt
from utils.logger import log_event

from PyQt5.QtGui import (
    QPixmap,
    QIcon
)

from database.auth_db import (
    register_user,
    login_user
)

# =====================================
# SPLASH SCREEN
# =====================================

from gui.splash_screen import (
    SplashScreen
)


class LoginPage(QWidget):

    def __init__(self, open_dashboard):

        super().__init__()

        self.open_dashboard = open_dashboard

        # =====================================
        # BASE DIRECTORY
        # =====================================

        BASE_DIR = os.path.abspath(
            os.path.join(
                os.path.dirname(__file__),
                ".."
            )
        )

        # =====================================
        # LOGO PATH
        # =====================================

        logo_path = os.path.join(
            BASE_DIR,
            "assests",
            "icons",
            "logo.png"
        )

        # =====================================
        # WINDOW SETTINGS
        # =====================================

        self.setWindowTitle(
            "Cipher Fortress Login"
        )

        self.setGeometry(
            450,
            120,
            700,
            750
        )

        # =====================================
        # WINDOW ICON
        # =====================================

        self.setWindowIcon(
            QIcon(logo_path)
        )

        # =====================================
        # GLOBAL STYLE
        # =====================================

        self.setStyleSheet("""

            QWidget {

                background-color: #0d1117;

                color: white;

                font-family: Segoe UI;
            }

            QFrame {

                background-color: #161b22;

                border: 2px solid #30363d;

                border-radius: 24px;
            }

            QLabel {

                color: white;
            }

            QLineEdit {

                background-color: #0d1117;

                border: 2px solid #30363d;

                border-radius: 14px;

                padding: 14px;

                color: white;

                font-size: 15px;
            }

            QLineEdit:focus {

                border: 2px solid cyan;
            }

            QPushButton {

                background-color: #21262d;

                border: 2px solid #30363d;

                border-radius: 14px;

                padding: 14px;

                color: white;

                font-size: 15px;

                font-weight: bold;
            }

            QPushButton:hover {

                background-color: cyan;

                color: black;

                border: 2px solid cyan;
            }

            QPushButton:pressed {

                background-color: #00b7ff;
            }

        """)

        # =====================================
        # MAIN LAYOUT
        # =====================================

        main_layout = QVBoxLayout()

        main_layout.setAlignment(
            Qt.AlignCenter
        )

        # =====================================
        # LOGIN CARD
        # =====================================

        card = QFrame()

        card.setFixedWidth(500)

        card_layout = QVBoxLayout()

        card_layout.setContentsMargins(
            40,
            40,
            40,
            40
        )

        card_layout.setSpacing(20)

        # =====================================
        # IMAGE LOGO
        # =====================================

        logo = QLabel()

        pixmap = QPixmap()

        pixmap.load(logo_path)

        if not pixmap.isNull():

            logo.setPixmap(
                pixmap.scaled(
                    220,
                    220,
                    Qt.KeepAspectRatio,
                    Qt.SmoothTransformation
                )
            )

        logo.setAlignment(
            Qt.AlignCenter
        )

        # =====================================
        # TITLE
        # =====================================

        title = QLabel(
            "Cipher Fortress"
        )

        title.setAlignment(
            Qt.AlignCenter
        )

        title.setStyleSheet("""

            font-size: 36px;

            font-weight: bold;

            color: cyan;
        """)

        # =====================================
        # SUBTITLE
        # =====================================

        subtitle = QLabel(
            "AI-Powered Cybersecurity Suite"
        )

        subtitle.setAlignment(
            Qt.AlignCenter
        )

        subtitle.setStyleSheet("""

            color: #8b949e;

            font-size: 15px;

            margin-bottom: 15px;
        """)

        # =====================================
        # USERNAME INPUT
        # =====================================

        self.username_input = QLineEdit()

        self.username_input.setPlaceholderText(
            "Enter username"
        )

        self.username_input.setMinimumHeight(
            55
        )

        # =====================================
        # PASSWORD INPUT
        # =====================================

        self.password_input = QLineEdit()

        self.password_input.setPlaceholderText(
            "Enter password"
        )

        self.password_input.setEchoMode(
            QLineEdit.Password
        )

        self.password_input.setMinimumHeight(
            55
        )

        # =====================================
        # LOGIN BUTTON
        # =====================================

        login_btn = QPushButton(
            "Login"
        )

        login_btn.setMinimumHeight(
            55
        )

        login_btn.clicked.connect(
            self.login
        )

        # =====================================
        # REGISTER BUTTON
        # =====================================

        register_btn = QPushButton(
            "Register"
        )

        register_btn.setMinimumHeight(
            55
        )

        register_btn.clicked.connect(
            self.register
        )

        # =====================================
        # FOOTER
        # =====================================

        footer = QLabel(
            "Enterprise Encryption • AI Threat Detection • Secure Access"
        )

        footer.setAlignment(
            Qt.AlignCenter
        )

        footer.setStyleSheet("""

            color: #6e7681;

            font-size: 12px;

            margin-top: 10px;
        """)

        # =====================================
        # ADD WIDGETS
        # =====================================

        card_layout.addWidget(logo)

        card_layout.addWidget(title)

        card_layout.addWidget(subtitle)

        card_layout.addWidget(
            self.username_input
        )

        card_layout.addWidget(
            self.password_input
        )

        card_layout.addWidget(login_btn)

        card_layout.addWidget(register_btn)

        card_layout.addWidget(footer)

        card.setLayout(card_layout)

        main_layout.addWidget(card)

        self.setLayout(main_layout)

    # =====================================
    # LOGIN FUNCTION
    # =====================================

    def login(self):

        username = (
            self.username_input.text()
        ).strip()

        password = (
            self.password_input.text()
        ).strip()

        if login_user(
            username,
            password
        ):

            # =====================================
            # PREMIUM SUCCESS POPUP
            # =====================================

            success_box = QMessageBox()

            success_box.setWindowTitle(
                "ACCESS GRANTED"
            )

            success_box.setText(
                "Welcome to Cipher Fortress"
            )

            success_box.setInformativeText(
                "Authentication Successful"
            )

            success_box.setIcon(
                QMessageBox.Information
            )

            success_box.setStyleSheet("""

                QMessageBox {

                    background-color: #0d1117;

                    color: white;

                    font-size: 14px;
                }

                QLabel {

                    color: white;

                    font-size: 15px;
                }

                QPushButton {

                    background-color: cyan;

                    color: black;

                    border-radius: 10px;

                    padding: 8px 18px;

                    font-weight: bold;

                    min-width: 80px;
                }

                QPushButton:hover {

                    background-color: #00b7ff;
                }

            """)

            success_box.exec_()
            log_event(
    "User Login Successful"
)

            # =====================================
            # SPLASH SCREEN
            # =====================================

            self.splash = SplashScreen(
                self.open_dashboard
            )

            self.splash.show()

            self.close()

        else:

            error_box = QMessageBox()

            error_box.setWindowTitle(
                "ACCESS DENIED"
            )

            error_box.setText(
                "Authentication Failed"
            )

            error_box.setInformativeText(
                "Invalid username or password"
            )

            error_box.setIcon(
                QMessageBox.Warning
            )

            error_box.setStyleSheet("""

                QMessageBox {

                    background-color: #0d1117;

                    color: white;

                    font-size: 14px;
                }

                QLabel {

                    color: white;

                    font-size: 15px;
                }

                QPushButton {

                    background-color: red;

                    color: white;

                    border-radius: 10px;

                    padding: 8px 18px;

                    font-weight: bold;

                    min-width: 80px;
                }

            """)

            error_box.exec_()

    # =====================================
    # REGISTER FUNCTION
    # =====================================

    def register(self):

        username = (
            self.username_input.text()
        ).strip()

        password = (
            self.password_input.text()
        ).strip()

        if not username or not password:

            QMessageBox.warning(
                self,
                "Error",
                "Enter username and password"
            )

            return

        success = register_user(
            username,
            password
        )

        if success:

            success_box = QMessageBox()

            success_box.setWindowTitle(
                "REGISTRATION SUCCESSFUL"
            )

            success_box.setText(
                "Account Created Successfully"
            )

            success_box.setInformativeText(
                "You can now login securely"
            )

            success_box.setIcon(
                QMessageBox.Information
            )

            success_box.setStyleSheet("""

                QMessageBox {

                    background-color: #0d1117;

                    color: white;
                }

                QLabel {

                    color: white;
                }

                QPushButton {

                    background-color: cyan;

                    color: black;

                    border-radius: 10px;

                    padding: 8px 18px;

                    font-weight: bold;
                }

            """)

            success_box.exec_()

        else:

            error_box = QMessageBox()

            error_box.setWindowTitle(
                "REGISTRATION FAILED"
            )

            error_box.setText(
                "Username Already Exists"
            )

            error_box.setIcon(
                QMessageBox.Warning
            )

            error_box.setStyleSheet("""

                QMessageBox {

                    background-color: #0d1117;

                    color: white;
                }

                QLabel {

                    color: white;
                }

                QPushButton {

                    background-color: red;

                    color: white;

                    border-radius: 10px;

                    padding: 8px 18px;

                    font-weight: bold;
                }

            """)

            error_box.exec_()