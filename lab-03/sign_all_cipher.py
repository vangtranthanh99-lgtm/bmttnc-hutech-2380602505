import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui.sign_all import Ui_MainWindow
import requests

BASE = "http://127.0.0.1:5000/api"


class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.btn_gen_keys.clicked.connect(self.call_api_gen_keys)
        self.ui.btn_sign_rsa.clicked.connect(lambda checked=False: self.call_api_sign("rsa", self.ui.txt_sign_rsa))
        self.ui.btn_verify_rsa.clicked.connect(lambda checked=False: self.call_api_verify("rsa", self.ui.txt_sign_rsa))
        self.ui.btn_sign_ecc.clicked.connect(lambda checked=False: self.call_api_sign("ecc", self.ui.txt_sign_ecc))
        self.ui.btn_verify_ecc.clicked.connect(lambda checked=False: self.call_api_verify("ecc", self.ui.txt_sign_ecc))

    def show_msg(self, text, icon=QMessageBox.Information):
        msg = QMessageBox()
        msg.setIcon(icon)
        msg.setText(text)
        msg.exec_()

    def call_api_gen_keys(self):
        try:
            for algo in ("rsa", "ecc"):
                response = requests.get("%s/%s/generate_keys" % (BASE, algo))
                if response.status_code != 200:
                    self.show_msg("Loi tao khoa %s" % algo.upper(), QMessageBox.Warning)
                    return
            self.show_msg("RSA + ECC keys generated successfully")
        except requests.exceptions.RequestException as e:
            self.show_msg("Khong ket noi duoc server: %s" % str(e), QMessageBox.Warning)

    def call_api_sign(self, algo, target):
        payload = {"message": self.ui.txt_info.toPlainText()}
        try:
            response = requests.post("%s/%s/sign" % (BASE, algo), json=payload)
            if response.status_code == 200:
                target.setText(response.json()["signature"])
                self.show_msg("Signed Successfully (%s)" % algo.upper())
            else:
                self.show_msg("Loi ky %s (da Generate Keys chua?)" % algo.upper(), QMessageBox.Warning)
        except requests.exceptions.RequestException as e:
            self.show_msg("Khong ket noi duoc server: %s" % str(e), QMessageBox.Warning)

    def call_api_verify(self, algo, source):
        payload = {
            "message": self.ui.txt_info.toPlainText(),
            "signature": source.toPlainText()
        }
        try:
            response = requests.post("%s/%s/verify" % (BASE, algo), json=payload)
            if response.status_code == 200:
                if response.json()["is_verified"]:
                    self.show_msg("Verified Successfully (%s)" % algo.upper())
                else:
                    self.show_msg("Verified Fail (%s)" % algo.upper())
            else:
                self.show_msg("Chu ky %s khong hop le (sai dinh dang)" % algo.upper(), QMessageBox.Warning)
        except requests.exceptions.RequestException as e:
            self.show_msg("Khong ket noi duoc server: %s" % str(e), QMessageBox.Warning)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())