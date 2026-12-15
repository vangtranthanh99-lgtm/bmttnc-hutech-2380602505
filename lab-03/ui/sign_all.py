from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(780, 360)
        MainWindow.setWindowTitle("RSA & ECC Digital Signature")
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        font = QtGui.QFont()
        font.setPointSize(14)
        font.setBold(True)
        self.label = QtWidgets.QLabel("RSA & ECC DIGITAL SIGNATURE", self.centralwidget)
        self.label.setGeometry(QtCore.QRect(0, 10, 780, 30))
        self.label.setFont(font)
        self.label.setAlignment(QtCore.Qt.AlignCenter)

        self.btn_gen_keys = QtWidgets.QPushButton("Generate Keys (RSA + ECC)", self.centralwidget)
        self.btn_gen_keys.setGeometry(QtCore.QRect(290, 50, 200, 28))
        self.btn_gen_keys.setObjectName("btn_gen_keys")

        self.label_2 = QtWidgets.QLabel("Information:", self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(20, 100, 80, 20))
        self.txt_info = QtWidgets.QTextEdit(self.centralwidget)
        self.txt_info.setGeometry(QtCore.QRect(110, 90, 650, 60))
        self.txt_info.setObjectName("txt_info")

        # ---- RSA (ben trai) ----
        self.label_3 = QtWidgets.QLabel("RSA Signature:", self.centralwidget)
        self.label_3.setGeometry(QtCore.QRect(20, 165, 150, 20))
        self.txt_sign_rsa = QtWidgets.QTextEdit(self.centralwidget)
        self.txt_sign_rsa.setGeometry(QtCore.QRect(20, 188, 360, 90))
        self.txt_sign_rsa.setObjectName("txt_sign_rsa")
        self.btn_sign_rsa = QtWidgets.QPushButton("Sign (RSA)", self.centralwidget)
        self.btn_sign_rsa.setGeometry(QtCore.QRect(20, 295, 110, 28))
        self.btn_sign_rsa.setObjectName("btn_sign_rsa")
        self.btn_verify_rsa = QtWidgets.QPushButton("Verify (RSA)", self.centralwidget)
        self.btn_verify_rsa.setGeometry(QtCore.QRect(270, 295, 110, 28))
        self.btn_verify_rsa.setObjectName("btn_verify_rsa")

        # ---- ECC (ben phai) ----
        self.label_4 = QtWidgets.QLabel("ECC Signature:", self.centralwidget)
        self.label_4.setGeometry(QtCore.QRect(400, 165, 150, 20))
        self.txt_sign_ecc = QtWidgets.QTextEdit(self.centralwidget)
        self.txt_sign_ecc.setGeometry(QtCore.QRect(400, 188, 360, 90))
        self.txt_sign_ecc.setObjectName("txt_sign_ecc")
        self.btn_sign_ecc = QtWidgets.QPushButton("Sign (ECC)", self.centralwidget)
        self.btn_sign_ecc.setGeometry(QtCore.QRect(400, 295, 110, 28))
        self.btn_sign_ecc.setObjectName("btn_sign_ecc")
        self.btn_verify_ecc = QtWidgets.QPushButton("Verify (ECC)", self.centralwidget)
        self.btn_verify_ecc.setGeometry(QtCore.QRect(650, 295, 110, 28))
        self.btn_verify_ecc.setObjectName("btn_verify_ecc")

        MainWindow.setCentralWidget(self.centralwidget)