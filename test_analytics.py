import sys

from PyQt5.QtWidgets import QApplication

from gui.analytics_page import AnalyticsPage

app = QApplication(sys.argv)

window = AnalyticsPage()

window.show()

sys.exit(app.exec_())