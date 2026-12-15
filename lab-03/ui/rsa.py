from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(800, 330)
        MainWindow.setWindowTitle("RSA Cipher")
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        font = QtGui.QFont()
        font.setPointSize(14)
        font.setBold(True)
        self.label = QtWidgets.QLabel("RSA CIPHER", self.centralwidget)
        self.label.setGeometry(QtCore.QRect(290, 10, 150, 30))
        self.label.setFont(font)
        self.btn_gen_keys = QtWidgets.QPushButton("Generate Keys", self.centralwidget)
        self.btn_gen_keys.setGeometry(QtCore.QRect(450, 12, 110, 26))
        self.btn_gen_keys.setObjectName("btn_gen_keys")

        self.label_2 = QtWidgets.QLabel("Plain Text:", self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(20, 60, 80, 20))
        self.txt_plain_text = QtWidgets.QTextEdit(self.centralwidget)
        self.txt_plain_text.setGeometry(QtCore.QRect(110, 50, 270, 80))
        self.txt_plain_text.setObjectName("txt_plain_text")

        self.label_3 = QtWidgets.QLabel("CipherText:", self.centralwidget)
        self.label_3.setGeometry(QtCore.QRect(20, 170, 80, 20))
        self.txt_cipher_text = QtWidgets.QTextEdit(self.centralwidget)
        self.txt_cipher_text.setGeometry(QtCore.QRect(110, 160, 270, 80))
        self.txt_cipher_text.setObjectName("txt_cipher_text")

        self.btn_encrypt = QtWidgets.QPushButton("Encrypt", self.centralwidget)
        self.btn_encrypt.setGeometry(QtCore.QRect(110, 265, 100, 28))
        self.btn_encrypt.setObjectName("btn_encrypt")
        self.btn_decrypt = QtWidgets.QPushButton("Decrypt", self.centralwidget)
        self.btn_decrypt.setGeometry(QtCore.QRect(280, 265, 100, 28))
        self.btn_decrypt.setObjectName("btn_decrypt")

        self.label_4 = QtWidgets.QLabel("Information:", self.centralwidget)
        self.label_4.setGeometry(QtCore.QRect(410, 60, 80, 20))
        self.txt_info = QtWidgets.QTextEdit(self.centralwidget)
        self.txt_info.setGeometry(QtCore.QRect(500, 50, 280, 80))
        self.txt_info.setObjectName("txt_info")

        self.label_5 = QtWidgets.QLabel("Signature:", self.centralwidget)
        self.label_5.setGeometry(QtCore.QRect(410, 170, 80, 20))
        self.txt_sign = QtWidgets.QTextEdit(self.centralwidget)
        self.txt_sign.setGeometry(QtCore.QRect(500, 160, 280, 80))
        self.txt_sign.setObjectName("txt_sign")

        self.btn_sign = QtWidgets.QPushButton("Sign", self.centralwidget)
        self.btn_sign.setGeometry(QtCore.QRect(500, 265, 100, 28))
        self.btn_sign.setObjectName("btn_sign")
        self.btn_verify = QtWidgets.QPushButton("Verify", self.centralwidget)
        self.btn_verify.setGeometry(QtCore.QRect(680, 265, 100, 28))
        self.btn_verify.setObjectName("btn_verify")

        MainWindow.setCentralWidget(self.centralwidget)