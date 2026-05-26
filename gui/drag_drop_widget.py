from PyQt5.QtWidgets import (
    QLabel,
    QMessageBox
)

from PyQt5.QtCore import Qt

from encryption.file_cipher import (
    encrypt_file
)

from encryption.logger import (
    write_log
)


class DragDropWidget(QLabel):

    def __init__(self, password_input):
        super().__init__()

        self.password_input = password_input

        # ENABLE DRAG DROP
        self.setAcceptDrops(True)

        # UI
        self.setText(
            "\n\n🔐 Drag & Drop Files Here\n"
        )

        self.setAlignment(
            Qt.AlignCenter
        )

        self.setStyleSheet("""
            QLabel {

                border: 3px dashed cyan;

                border-radius: 20px;

                background-color: #0d1117;

                color: cyan;

                font-size: 20px;

                padding: 40px;
            }
        """)

    # =====================================
    # DRAG ENTER EVENT
    # =====================================

    def dragEnterEvent(self, event):

        if event.mimeData().hasUrls():

            event.accept()

        else:

            event.ignore()

    # =====================================
    # DROP EVENT
    # =====================================

    def dropEvent(self, event):

        password = (
            self.password_input.text()
        )

        if not password:

            QMessageBox.warning(
                self,
                "Password Missing",
                "Enter password first."
            )

            return

        files = event.mimeData().urls()

        for file in files:

            file_path = (
                file.toLocalFile()
            )

            try:

                encrypted_file = encrypt_file(
                    file_path,
                    password
                )

                write_log(
                    f"Drag-Drop Encrypted: {file_path}"
                )

                QMessageBox.information(
                    self,
                    "Success",
                    f"Encrypted:\n{encrypted_file}"
                )

            except Exception as e:

                QMessageBox.critical(
                    self,
                    "Error",
                    str(e)
                )