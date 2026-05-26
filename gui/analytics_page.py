# ============================================
# FILE: gui/analytics_page.py
# FUTURISTIC CYBER ANALYTICS PAGE
# ============================================

from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QFrame,
    QHBoxLayout
)

from PyQt5.QtCore import Qt

from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure


# ============================================
# ANALYTICS PAGE
# ============================================

class AnalyticsPage(QWidget):

    def __init__(self):

        super().__init__()

        # ====================================
        # MAIN LAYOUT
        # ====================================

        self.main_layout = QVBoxLayout()

        self.main_layout.setContentsMargins(
            25,
            25,
            25,
            25
        )

        self.main_layout.setSpacing(20)

        self.setLayout(self.main_layout)

        # ====================================
        # PAGE BACKGROUND
        # ====================================

        self.setStyleSheet("""

            QWidget {

                background-color: #020817;
            }

        """)

        # ====================================
        # TITLE
        # ====================================

        title = QLabel(
            "Live Cybersecurity Analytics"
        )

        title.setStyleSheet("""

            color: #00e5ff;

            font-size: 34px;

            font-weight: bold;

            letter-spacing: 1px;
        """)

        self.main_layout.addWidget(title)

        # ====================================
        # SUBTITLE
        # ====================================

        subtitle = QLabel(
            "Real-time encryption monitoring and AI threat intelligence."
        )

        subtitle.setStyleSheet("""

            color: #7c8aa5;

            font-size: 13px;

            margin-bottom: 10px;
        """)

        self.main_layout.addWidget(subtitle)

        # ====================================
        # STATS CARDS LAYOUT
        # ====================================

        cards_layout = QHBoxLayout()

        cards_layout.setSpacing(18)

        # ====================================
        # CARD FUNCTION
        # ====================================

        def create_card(title_text, value, glow):

            card = QFrame()

            card.setFixedHeight(140)

            card.setStyleSheet(f"""

                QFrame {{

                    background-color: #07101d;

                    border: 2px solid {glow};

                    border-radius: 20px;
                }}

            """)

            layout = QVBoxLayout()

            layout.setContentsMargins(
                20,
                20,
                20,
                20
            )

            # TITLE
            title = QLabel(title_text)

            title.setStyleSheet(f"""

                color: {glow};

                font-size: 16px;

                font-weight: bold;
            """)

            # VALUE
            number = QLabel(str(value))

            number.setStyleSheet("""

                color: white;

                font-size: 42px;

                font-weight: bold;
            """)

            number.setAlignment(Qt.AlignCenter)

            layout.addWidget(title)

            layout.addStretch()

            layout.addWidget(number)

            layout.addStretch()

            card.setLayout(layout)

            return card

        # ====================================
        # CARDS
        # ====================================

        encrypt_card = create_card(
            "AES Encryptions",
            248,
            "#00e5ff"
        )

        decrypt_card = create_card(
            "Decryptions",
            173,
            "#00ff9d"
        )

        threat_card = create_card(
            "Threat Alerts",
            12,
            "#ff4d6d"
        )

        fail_card = create_card(
            "Failed Attempts",
            31,
            "#8b5cf6"
        )

        cards_layout.addWidget(encrypt_card)

        cards_layout.addWidget(decrypt_card)

        cards_layout.addWidget(threat_card)

        cards_layout.addWidget(fail_card)

        self.main_layout.addLayout(cards_layout)

        # ====================================
        # GRAPH CARD
        # ====================================

        graph_card = QFrame()

        graph_card.setStyleSheet("""

            QFrame {

                background-color: #07101d;

                border: 1px solid #122033;

                border-radius: 22px;
            }

        """)

        graph_layout = QVBoxLayout()

        graph_layout.setContentsMargins(
            20,
            20,
            20,
            20
        )

        # GRAPH TITLE
        graph_title = QLabel(
            "Live Security Metrics"
        )

        graph_title.setStyleSheet("""

            color: #00e5ff;

            font-size: 22px;

            font-weight: bold;
        """)

        graph_layout.addWidget(graph_title)

        # ====================================
        # MATPLOTLIB FIGURE
        # ====================================

        self.figure = Figure(
            facecolor="#07101d"
        )

        self.canvas = FigureCanvas(
            self.figure
        )

        self.canvas.setStyleSheet("""

            background-color: #07101d;

            border-radius: 16px;
        """)

        graph_layout.addWidget(self.canvas)

        graph_card.setLayout(graph_layout)

        self.main_layout.addWidget(graph_card)

        # ====================================
        # DRAW GRAPH
        # ====================================

        self.plot_graph()

        # ====================================
        # BUTTONS
        # ====================================

        button_layout = QHBoxLayout()

        button_layout.setSpacing(20)

        # ====================================
        # BUTTON STYLE
        # ====================================

        def create_button(text, glow):

            btn = QPushButton(text)

            btn.setMinimumHeight(55)

            btn.setCursor(
                Qt.PointingHandCursor
            )

            btn.setStyleSheet(f"""

                QPushButton {{

                    background-color: #0b1424;

                    border: 2px solid {glow};

                    border-radius: 16px;

                    color: white;

                    font-size: 14px;

                    font-weight: bold;
                }}

                QPushButton:hover {{

                    background-color: {glow};

                    color: black;
                }}

            """)

            return btn

        # BUTTONS
        pdf_btn = create_button(
            "Generate PDF Report",
            "#00e5ff"
        )

        refresh_btn = create_button(
            "Refresh Analytics",
            "#8b5cf6"
        )

        button_layout.addWidget(pdf_btn)

        button_layout.addWidget(refresh_btn)

        self.main_layout.addLayout(button_layout)

    # ====================================
    # GRAPH FUNCTION
    # ====================================

    def plot_graph(self):

        self.figure.clear()

        ax = self.figure.add_subplot(111)

        # DARK THEME
        ax.set_facecolor("#07101d")

        # DATA
        labels = [

            "Encrypt",
            "Decrypt",
            "Threats",
            "Failures"
        ]

        values = [
            248,
            173,
            12,
            31
        ]

        colors = [

            "#00e5ff",
            "#00ff9d",
            "#ff4d6d",
            "#8b5cf6"
        ]

        # BAR CHART
        ax.bar(
            labels,
            values,
            color=colors
        )

        # TITLE
        ax.set_title(
            "Cybersecurity Activity",
            color="white",
            fontsize=18,
            fontweight="bold"
        )

        # AXIS COLORS
        ax.tick_params(
            axis='x',
            colors='white'
        )

        ax.tick_params(
            axis='y',
            colors='white'
        )

        # REMOVE SPINES
        for spine in ax.spines.values():

            spine.set_color("#122033")

        # GRID
        ax.grid(
            color="#122033",
            linestyle="--",
            linewidth=0.5
        )

        self.canvas.draw()