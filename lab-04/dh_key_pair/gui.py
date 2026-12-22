import sys
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QTextEdit, QPushButton, QLabel, QMessageBox)
from cryptography.hazmat.primitives import serialization

import server as dh_server
import client as dh_client


class DHWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.server_private = None
        self.server_public = None
        self.setWindowTitle("Diffie-Hellman Key Exchange")
        self.resize(760, 640)
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        title = QLabel("DIFFIE-HELLMAN KEY EXCHANGE")
        f = QFont()
        f.setPointSize(14)
        f.setBold(True)
        title.setFont(f)
        layout.addWidget(title)

        self.btn_server = QPushButton("1. Server: Tao cap khoa va luu server_public_key.pem")
        self.btn_client = QPushButton("2. Client: Doc khoa cong khai cua server, tinh shared secret")
        layout.addWidget(self.btn_server)
        layout.addWidget(self.btn_client)

        layout.addWidget(QLabel("Server public key (PEM):"))
        self.txt_pem = QTextEdit()
        self.txt_pem.setReadOnly(True)
        layout.addWidget(self.txt_pem, 2)

        layout.addWidget(QLabel("Shared secret phia Client (hex):"))
        self.txt_client_secret = QTextEdit()
        self.txt_client_secret.setReadOnly(True)
        layout.addWidget(self.txt_client_secret, 2)

        layout.addWidget(QLabel("Shared secret phia Server (hex):"))
        self.txt_server_secret = QTextEdit()
        self.txt_server_secret.setReadOnly(True)
        layout.addWidget(self.txt_server_secret, 2)

        self.lbl_result = QLabel("")
        layout.addWidget(self.lbl_result)

        self.btn_server.clicked.connect(self.gen_server)
        self.btn_client.clicked.connect(self.gen_client)

    def gen_server(self):
        parameters = dh_server.generate_dh_parameters()
        self.server_private, self.server_public = dh_server.generate_server_key_pair(parameters)
        pem = self.server_public.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )
        with open("server_public_key.pem", "wb") as fh:
            fh.write(pem)
        self.txt_pem.setPlainText(pem.decode())
        self.txt_client_secret.clear()
        self.txt_server_secret.clear()
        self.lbl_result.setText("Da tao server_public_key.pem")

    def gen_client(self):
        try:
            with open("server_public_key.pem", "rb") as fh:
                server_public_key = serialization.load_pem_public_key(fh.read())
        except FileNotFoundError:
            QMessageBox.warning(self, "Loi", "Chua co server_public_key.pem, hay bam nut 1 truoc.")
            return
        parameters = server_public_key.parameters()
        client_private, client_public = dh_client.generate_client_key_pair(parameters)
        client_secret = dh_client.derive_shared_secret(client_private, server_public_key)
        self.txt_client_secret.setPlainText(client_secret.hex())

        if self.server_private is None:
            self.txt_server_secret.setPlainText("(Server chua tao khoa trong cua so nay, khong the tinh)")
            self.lbl_result.setText("Chi co phia Client. Bam nut 1 trong cua so nay de so sanh hai phia.")
            return
        server_secret = self.server_private.exchange(client_public)
        self.txt_server_secret.setPlainText(server_secret.hex())
        if server_secret == client_secret:
            self.lbl_result.setText("KET QUA: Hai ben tinh ra CUNG MOT shared secret.")
        else:
            self.lbl_result.setText("KET QUA: Hai shared secret KHAC nhau (server_public_key.pem co the la khoa cu).")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = DHWindow()
    window.show()
    sys.exit(app.exec_())