from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(457, 351)
        MainWindow.setWindowTitle("Caesar Cipher")
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        font = QtGui.QFont()
        font.setPointSize(14)
        font.setBold(True)
        self.label = QtWidgets.QLabel("CAESAR CIPHER", self.centralwidget)
        self.label.setGeometry(QtCore.QRect(0, 10, 457, 30))
        self.label.setFont(font)
        self.label.setAlignment(QtCore.Qt.AlignCenter)

        self.label_2 = QtWidgets.QLabel("Plain Text:", self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(20, 60, 80, 20))
        self.txt_plain_text = QtWidgets.QTextEdit(self.centralwidget)
        self.txt_plain_text.setGeometry(QtCore.QRect(100, 50, 340, 80))
        self.txt_plain_text.setObjectName("txt_plain_text")

        self.label_3 = QtWidgets.QLabel("Key:", self.centralwidget)
        self.label_3.setGeometry(QtCore.QRect(20, 150, 80, 20))
        self.txt_key = QtWidgets.QLineEdit(self.centralwidget)
        self.txt_key.setGeometry(QtCore.QRect(100, 147, 340, 25))
        self.txt_key.setObjectName("txt_key")

        self.label_4 = QtWidgets.QLabel("CipherText:", self.centralwidget)
        self.label_4.setGeometry(QtCore.QRect(20, 190, 80, 20))
        self.txt_cipher_text = QtWidgets.QTextEdit(self.centralwidget)
        self.txt_cipher_text.setGeometry(QtCore.QRect(100, 185, 340, 80))
        self.txt_cipher_text.setObjectName("txt_cipher_text")

        self.btn_encrypt = QtWidgets.QPushButton("Encrypt", self.centralwidget)
        self.btn_encrypt.setGeometry(QtCore.QRect(100, 285, 100, 28))
        self.btn_encrypt.setObjectName("btn_encrypt")
        self.btn_decrypt = QtWidgets.QPushButton("Decrypt", self.centralwidget)
        self.btn_decrypt.setGeometry(QtCore.QRect(340, 285, 100, 28))
        self.btn_decrypt.setObjectName("btn_decrypt")

        MainWindow.setCentralWidget(self.centralwidget)