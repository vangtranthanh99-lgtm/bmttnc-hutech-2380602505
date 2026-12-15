from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(452, 297)
        MainWindow.setWindowTitle("ECC Cipher")
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        font = QtGui.QFont()
        font.setPointSize(14)
        font.setBold(True)
        self.label = QtWidgets.QLabel("ECC CIPHER", self.centralwidget)
        self.label.setGeometry(QtCore.QRect(120, 10, 150, 30))
        self.label.setFont(font)
        self.btn_gen_keys = QtWidgets.QPushButton("Generate Keys", self.centralwidget)
        self.btn_gen_keys.setGeometry(QtCore.QRect(280, 12, 110, 26))
        self.btn_gen_keys.setObjectName("btn_gen_keys")

        self.label_2 = QtWidgets.QLabel("Information:", self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(20, 60, 80, 20))
        self.txt_info = QtWidgets.QTextEdit(self.centralwidget)
        self.txt_info.setGeometry(QtCore.QRect(110, 50, 320, 80))
        self.txt_info.setObjectName("txt_info")

        self.label_3 = QtWidgets.QLabel("Signature:", self.centralwidget)
        self.label_3.setGeometry(QtCore.QRect(20, 160, 80, 20))
        self.txt_sign = QtWidgets.QTextEdit(self.centralwidget)
        self.txt_sign.setGeometry(QtCore.QRect(110, 150, 320, 80))
        self.txt_sign.setObjectName("txt_sign")

        self.btn_sign = QtWidgets.QPushButton("Sign", self.centralwidget)
        self.btn_sign.setGeometry(QtCore.QRect(110, 250, 100, 28))
        self.btn_sign.setObjectName("btn_sign")
        self.btn_verify = QtWidgets.QPushButton("Verify", self.centralwidget)
        self.btn_verify.setGeometry(QtCore.QRect(330, 250, 100, 28))
        self.btn_verify.setObjectName("btn_verify")

        MainWindow.setCentralWidget(self.centralwidget)