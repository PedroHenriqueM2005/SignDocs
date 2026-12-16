import sys
from PyQt5.QtWidgets import QApplication
from main_window import MainWindow
from styles import APP_STYLESHEET
from logger import setup_logger


def main():
    setup_logger()
    app = QApplication(sys.argv)
    app.setApplicationName("SignDocs")
    app.setStyleSheet(APP_STYLESHEET)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
