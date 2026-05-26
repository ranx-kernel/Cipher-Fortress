# =========================================================
# FILE: gui/dashboard.py
# FULL FUTURISTIC DASHBOARD
# =========================================================

from PyQt5.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QPushButton,
    QLabel,
    QTextEdit,
    QStackedWidget,
    QFrame
)

from PyQt5.QtCore import (
    Qt,
    QTimer,
    QSize
)

from PyQt5.QtGui import (
    QFont,
    QPixmap,
    QIcon
)

# =========================================================
# IMPORT PAGES
# =========================================================

from gui.aes_page import AESPage
from gui.file_page import FilePage
from gui.hybrid_page import HybridPage
from gui.analytics_page import AnalyticsPage
from gui.logs_page import LogsPage


# =========================================================
# DASHBOARD CLASS
# =========================================================

class Dashboard(QWidget):

    def __init__(self):

        super().__init__()

        self.setWindowTitle(
            "Cipher Fortress"
        )

        self.setGeometry(
            20,
            20,
            1850,
            980
        )

        self.setStyleSheet(
            """
            QWidget{
                background-color:#020817;
                color:white;
                font-family:Segoe UI;
            }
            """
        )

        self.init_ui()

        # =====================================================
        # LIVE TERMINAL TIMER
        # =====================================================

        self.terminal_timer = QTimer()

        self.terminal_timer.timeout.connect(
            self.update_terminal
        )

        self.terminal_timer.start(1000)

        self.update_terminal()

    # =========================================================
    # UI
    # =========================================================

    def init_ui(self):

        main_layout = QHBoxLayout(self)

        # =====================================================
        # SIDEBAR
        # =====================================================

        sidebar = QFrame()

        sidebar.setFixedWidth(360)

        sidebar.setStyleSheet(
            """
            QFrame{
                background:#031229;
                border:2px solid #00e5ff;
                border-radius:28px;
            }
            """
        )

        sidebar_layout = QVBoxLayout(sidebar)

        # =====================================================
        # LOGO IMAGE
        # =====================================================

        logo_image = QLabel()

        pixmap = QPixmap(
            "assests/icons/logo.png"
        )

        logo_image.setPixmap(
            pixmap.scaled(
                100,
                100,
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
        )

        logo_image.setAlignment(
            Qt.AlignCenter
        )

        sidebar_layout.addSpacing(15)

        sidebar_layout.addWidget(
            logo_image
        )

        # =====================================================
        # TITLE
        # =====================================================

        logo = QLabel(
            "Cipher\nFortress"
        )

        logo.setFont(
            QFont(
                "Segoe UI",
                28,
                QFont.Bold
            )
        )

        logo.setAlignment(
            Qt.AlignCenter
        )

        logo.setStyleSheet(
            """
            color:#00e5ff;
            margin-top:5px;
            """
        )

        sidebar_layout.addWidget(
            logo
        )

        # =====================================================
        # SUBTITLE
        # =====================================================

        subtitle = QLabel(
            "AI-Powered Cybersecurity Suite"
        )

        subtitle.setAlignment(
            Qt.AlignCenter
        )

        subtitle.setStyleSheet(
            """
            color:#d1d5db;
            font-size:15px;
            margin-bottom:25px;
            """
        )

        sidebar_layout.addWidget(
            subtitle
        )

        # =====================================================
        # BUTTON STYLE
        # =====================================================

        button_style = """
        QPushButton{
            background:#07162f;
            border:2px solid #132544;
            border-radius:22px;
            padding:22px;
            font-size:17px;
            font-weight:bold;
            color:white;
            text-align:left;
        }

        QPushButton:hover{
            border:2px solid #00e5ff;
            color:#00e5ff;
            background:#0b1f3f;
        }
        """

        # =====================================================
        # AES BUTTON
        # =====================================================

        self.aes_btn = QPushButton(
            "  AES Encryption"
        )

        self.aes_btn.setIcon(
            QIcon(
                "assests/icons/aes.png"
            )
        )

        self.aes_btn.setIconSize(
            QSize(28, 28)
        )

        # =====================================================
        # FILE BUTTON
        # =====================================================

        self.file_btn = QPushButton(
            "  File Encryption"
        )

        self.file_btn.setIcon(
            QIcon(
                "assests/icons/file.png"
            )
        )

        self.file_btn.setIconSize(
            QSize(28, 28)
        )

        # =====================================================
        # HYBRID BUTTON
        # =====================================================

        self.hybrid_btn = QPushButton(
            "  Hybrid Security"
        )

        self.hybrid_btn.setIcon(
            QIcon(
                "assests/icons/shield.png"
            )
        )

        self.hybrid_btn.setIconSize(
            QSize(28, 28)
        )

        # =====================================================
        # ANALYTICS BUTTON
        # =====================================================

        self.analytics_btn = QPushButton(
            "  Analytics"
        )

        self.analytics_btn.setIcon(
            QIcon(
                "assests/icons/analytics.png"
            )
        )

        self.analytics_btn.setIconSize(
            QSize(28, 28)
        )

        # =====================================================
        # LOGS BUTTON
        # =====================================================

        self.logs_btn = QPushButton(
            "  Audit Logs"
        )

        self.logs_btn.setIcon(
            QIcon(
                "assests/icons/logs.png"
            )
        )

        self.logs_btn.setIconSize(
            QSize(28, 28)
        )

        buttons = [
            self.aes_btn,
            self.file_btn,
            self.hybrid_btn,
            self.analytics_btn,
            self.logs_btn
        ]

        for btn in buttons:

            btn.setMinimumHeight(90)

            btn.setStyleSheet(
                button_style
            )

            sidebar_layout.addWidget(btn)

        sidebar_layout.addStretch()

        # =====================================================
        # SECURITY BOX
        # =====================================================

        security_box = QFrame()

        security_box.setFixedHeight(180)

        security_box.setStyleSheet(
            """
            QFrame{
                background:#041528;
                border:2px solid #00e5ff;
                border-radius:25px;
            }
            """
        )

        sec_layout = QVBoxLayout(security_box)

        sec_title = QLabel(
            "Securing Your World"
        )

        sec_title.setAlignment(
            Qt.AlignCenter
        )

        sec_title.setFont(
            QFont(
                "Segoe UI",
                20,
                QFont.Bold
            )
        )

        sec_title.setStyleSheet(
            "color:#00e5ff;"
        )

        sec_desc = QLabel(
            "With Advanced Military Grade Encryption"
        )

        sec_desc.setAlignment(
            Qt.AlignCenter
        )

        sec_desc.setStyleSheet(
            """
            color:white;
            font-size:13px;
            """
        )

        sec_layout.addStretch()
        sec_layout.addWidget(sec_title)
        sec_layout.addWidget(sec_desc)
        sec_layout.addStretch()

        sidebar_layout.addWidget(
            security_box
        )

        # =====================================================
        # CENTER FRAME
        # =====================================================

        center_frame = QFrame()

        center_frame.setStyleSheet(
            """
            QFrame{
                background:#041126;
                border-radius:30px;
            }
            """
        )

        center_layout = QVBoxLayout(center_frame)

        self.stack = QStackedWidget()

        # =====================================================
        # PAGES
        # =====================================================

        self.aes_page = AESPage()
        self.file_page = FilePage()
        self.hybrid_page = HybridPage()
        self.analytics_page = AnalyticsPage()
        self.logs_page = LogsPage()

        self.stack.addWidget(self.aes_page)
        self.stack.addWidget(self.file_page)
        self.stack.addWidget(self.hybrid_page)
        self.stack.addWidget(self.analytics_page)
        self.stack.addWidget(self.logs_page)

        center_layout.addWidget(
            self.stack
        )

        # =====================================================
        # TERMINAL FRAME
        # =====================================================

        terminal_frame = QFrame()

        terminal_frame.setFixedWidth(540)

        terminal_frame.setStyleSheet(
            """
            QFrame{
                background:#031229;
                border:2px solid #00e5ff;
                border-radius:28px;
            }
            """
        )

        terminal_layout = QVBoxLayout(
            terminal_frame
        )

        terminal_title = QLabel(
            "⚡ Live Security Terminal"
        )

        terminal_title.setFont(
            QFont(
                "Consolas",
                18,
                QFont.Bold
            )
        )

        terminal_title.setStyleSheet(
            """
            color:#00ffee;
            padding:10px;
            """
        )

        terminal_layout.addWidget(
            terminal_title
        )

        # =====================================================
        # TERMINAL
        # =====================================================

        self.terminal = QTextEdit()

        self.terminal.setReadOnly(True)

        self.terminal.setStyleSheet(
            """
            QTextEdit{
                background:black;
                border:2px solid #00ffee;
                border-radius:20px;
                padding:18px;
                color:#00ff88;
                font-size:15px;
                font-family:Consolas;
            }
            """
        )

        terminal_layout.addWidget(
            self.terminal
        )

        # =====================================================
        # ADD TO MAIN LAYOUT
        # =====================================================

        main_layout.addWidget(
            sidebar
        )

        main_layout.addWidget(
            center_frame
        )

        main_layout.addWidget(
            terminal_frame
        )

        # =====================================================
        # BUTTON CONNECTIONS
        # =====================================================

        self.aes_btn.clicked.connect(
            lambda: self.stack.setCurrentWidget(
                self.aes_page
            )
        )

        self.file_btn.clicked.connect(
            lambda: self.stack.setCurrentWidget(
                self.file_page
            )
        )

        self.hybrid_btn.clicked.connect(
            lambda: self.stack.setCurrentWidget(
                self.hybrid_page
            )
        )

        self.analytics_btn.clicked.connect(
            lambda: self.stack.setCurrentWidget(
                self.analytics_page
            )
        )

        self.logs_btn.clicked.connect(
            lambda: self.stack.setCurrentWidget(
                self.logs_page
            )
        )

    # =========================================================
    # LIVE TERMINAL
    # =========================================================

    def update_terminal(self):

        try:

            with open(
                "logs/audit.log",
                "r"
            ) as file:

                logs = file.readlines()

            latest_logs = logs[-15:]

            final_logs = "".join(
                latest_logs
            )

            self.terminal.setPlainText(
                final_logs
            )

            scrollbar = self.terminal.verticalScrollBar()

            scrollbar.setValue(
                scrollbar.maximum()
            )

        except Exception as error:

            self.terminal.setPlainText(
                f"Waiting for logs...\n\n{error}"
            )