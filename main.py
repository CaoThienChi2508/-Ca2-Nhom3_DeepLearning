import sys

from PyQt5.QtWidgets import QApplication

from ui.main_window import MainWindow

if __name__ == "__main__":

    app = QApplication(sys.argv)

    cua_so = MainWindow()

    cua_so.show()

    sys.exit(
        app.exec_()
    )