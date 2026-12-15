import sys
from PyQt5.QtWidgets import QApplication
from ui.playfair import Ui_MainWindow
from classic_base import ClassicApp

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ClassicApp(Ui_MainWindow, "playfair")
    window.show()
    sys.exit(app.exec_())