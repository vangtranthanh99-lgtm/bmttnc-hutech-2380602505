import requests
from PyQt5.QtWidgets import QMainWindow, QMessageBox


class ClassicApp(QMainWindow):
    def __init__(self, ui_class, name):
        super().__init__()
        self.name = name
        self.ui = ui_class()
        self.ui.setupUi(self)
        self.ui.btn_encrypt.clicked.connect(self.call_api_encrypt)
        self.ui.btn_decrypt.clicked.connect(self.call_api_decrypt)

    def show_msg(self, text, icon=QMessageBox.Information):
        msg = QMessageBox()
        msg.setIcon(icon)
        msg.setText(text)
        msg.exec_()

    def call_api(self, action, payload, field, target, ok_text):
        url = "http://127.0.0.1:5000/api/%s/%s" % (self.name, action)
        try:
            response = requests.post(url, json=payload)
            data = response.json()
            if response.status_code == 200:
                target.setText(data[field])
                self.show_msg(ok_text)
            else:
                self.show_msg(data.get("error", "Error while calling API"), QMessageBox.Warning)
        except requests.exceptions.RequestException as e:
            self.show_msg("Khong ket noi duoc server: %s" % str(e), QMessageBox.Warning)
        except ValueError:
            self.show_msg("Server tra ve loi (xem terminal cua api.py)", QMessageBox.Warning)

    def call_api_encrypt(self):
        payload = {
            "plain_text": self.ui.txt_plain_text.toPlainText(),
            "key": self.ui.txt_key.text()
        }
        self.call_api("encrypt", payload, "encrypted_message",
                      self.ui.txt_cipher_text, "Encrypted Successfully")

    def call_api_decrypt(self):
        payload = {
            "cipher_text": self.ui.txt_cipher_text.toPlainText(),
            "key": self.ui.txt_key.text()
        }
        self.call_api("decrypt", payload, "decrypted_message",
                      self.ui.txt_plain_text, "Decrypted Successfully")