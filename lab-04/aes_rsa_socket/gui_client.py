import sys
import socket
import threading
from PyQt5.QtCore import pyqtSignal
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QTextEdit, QLineEdit, QPushButton, QLabel, QMessageBox)
from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.PublicKey import RSA
from Crypto.Util.Padding import pad, unpad

HOST, PORT = 'localhost', 12345


def encrypt_message(key, message):
    cipher = AES.new(key, AES.MODE_CBC)
    ciphertext = cipher.encrypt(pad(message.encode(), AES.block_size))
    return cipher.iv + ciphertext


def decrypt_message(key, encrypted_message):
    iv = encrypted_message[:AES.block_size]
    ciphertext = encrypted_message[AES.block_size:]
    cipher = AES.new(key, AES.MODE_CBC, iv)
    return unpad(cipher.decrypt(ciphertext), AES.block_size).decode()


class ChatWindow(QMainWindow):
    received = pyqtSignal(str)
    disconnected = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.sock = None
        self.aes_key = None
        self.closing = False

        self.setWindowTitle("AES + RSA Socket Chat")
        self.resize(520, 460)
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        top = QHBoxLayout()
        self.lbl_status = QLabel("Chua ket noi")
        self.btn_connect = QPushButton("Connect")
        top.addWidget(self.lbl_status, 1)
        top.addWidget(self.btn_connect)
        layout.addLayout(top)

        self.txt_chat = QTextEdit()
        self.txt_chat.setReadOnly(True)
        layout.addWidget(self.txt_chat, 1)

        bottom = QHBoxLayout()
        self.txt_message = QLineEdit()
        self.txt_message.setPlaceholderText("Nhap tin nhan ('exit' de ngat ket noi)")
        self.btn_send = QPushButton("Send")
        self.btn_send.setEnabled(False)
        bottom.addWidget(self.txt_message, 1)
        bottom.addWidget(self.btn_send)
        layout.addLayout(bottom)

        self.btn_connect.clicked.connect(self.connect_server)
        self.btn_send.clicked.connect(self.send_message)
        self.txt_message.returnPressed.connect(self.send_message)
        self.received.connect(self.on_received)
        self.disconnected.connect(self.on_disconnected)

    def log(self, text):
        self.txt_chat.append(text)

    def connect_server(self):
        self.lbl_status.setText("Dang ket noi (tao khoa RSA 2048)...")
        self.btn_connect.setEnabled(False)
        QApplication.processEvents()
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.connect((HOST, PORT))
            client_key = RSA.generate(2048)
            sock.recv(2048)  # public key cua server (khong dung)
            sock.send(client_key.publickey().export_key(format='PEM'))
            encrypted_aes_key = sock.recv(2048)
            self.aes_key = PKCS1_OAEP.new(client_key).decrypt(encrypted_aes_key)
        except (OSError, ValueError) as e:
            self.lbl_status.setText("Chua ket noi")
            self.btn_connect.setEnabled(True)
            QMessageBox.warning(self, "Loi", "Khong ket noi duoc server (da chay server.py chua?)\n%s" % e)
            return
        self.sock = sock
        self.lbl_status.setText("Da ket noi %s:%d - da nhan khoa AES (ma hoa bang RSA)" % (HOST, PORT))
        self.log("[He thong] Ket noi thanh cong, trao doi khoa xong.")
        self.btn_send.setEnabled(True)
        threading.Thread(target=self.receive_loop, args=(sock, self.aes_key), daemon=True).start()

    def receive_loop(self, sock, key):
        while True:
            try:
                data = sock.recv(1024)
                if not data:
                    break
                self.received.emit(decrypt_message(key, data))
            except (OSError, ValueError):
                break
        if not self.closing:
            self.disconnected.emit()

    def on_received(self, text):
        self.log("Nguoi khac: " + text)

    def on_disconnected(self):
        self.sock = None
        self.btn_send.setEnabled(False)
        self.btn_connect.setEnabled(True)
        self.lbl_status.setText("Chua ket noi")
        self.log("[He thong] Da ngat ket noi.")

    def close_connection(self):
        sock, self.sock = self.sock, None
        if sock:
            try:
                sock.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass
            sock.close()

    def send_message(self):
        message = self.txt_message.text().strip()
        if not message or not self.sock:
            return
        try:
            self.sock.send(encrypt_message(self.aes_key, message))
        except OSError as e:
            QMessageBox.warning(self, "Loi", str(e))
            return
        self.txt_message.clear()
        if message == "exit":
            self.close_connection()
        else:
            self.log("Toi: " + message)

    def closeEvent(self, event):
        self.closing = True
        if self.sock:
            try:
                self.sock.send(encrypt_message(self.aes_key, "exit"))
            except OSError:
                pass
            self.close_connection()
        event.accept()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ChatWindow()
    window.show()
    sys.exit(app.exec_())