import sys
import hashlib
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QTextEdit, QPushButton, QLabel, QComboBox)

from md5_hash import md5 as md5_custom
from md5_library import calculate_md5

ALGOS = [
    "MD5 (tu cai dat)",
    "MD5 (thu vien)",
    "SHA-256",
    "SHA-3 (256)",
    "BLAKE2b",
]


def compute(algo, data):
    if algo == ALGOS[0]:
        return md5_custom(data)
    if algo == ALGOS[1]:
        return calculate_md5(data.decode('utf-8'))
    if algo == ALGOS[2]:
        return hashlib.sha256(data).hexdigest()
    if algo == ALGOS[3]:
        return hashlib.sha3_256(data).hexdigest()
    return hashlib.blake2b(data, digest_size=64).hexdigest()


class HashWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Hash Functions")
        self.resize(640, 420)
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        title = QLabel("HASH FUNCTIONS")
        f = QFont()
        f.setPointSize(14)
        f.setBold(True)
        title.setFont(f)
        layout.addWidget(title)

        row = QHBoxLayout()
        row.addWidget(QLabel("Thuat toan:"))
        self.cmb_algo = QComboBox()
        self.cmb_algo.addItems(ALGOS)
        row.addWidget(self.cmb_algo, 1)
        self.btn_hash = QPushButton("Hash")
        row.addWidget(self.btn_hash)
        layout.addLayout(row)

        layout.addWidget(QLabel("Chuoi can bam:"))
        self.txt_input = QTextEdit()
        layout.addWidget(self.txt_input, 1)

        layout.addWidget(QLabel("Ma bam (hex):"))
        self.txt_output = QTextEdit()
        self.txt_output.setReadOnly(True)
        layout.addWidget(self.txt_output, 1)

        self.lbl_note = QLabel("")
        layout.addWidget(self.lbl_note)

        self.btn_hash.clicked.connect(self.do_hash)

    def do_hash(self):
        data = self.txt_input.toPlainText().encode('utf-8')
        algo = self.cmb_algo.currentText()
        self.txt_output.setPlainText(compute(algo, data))
        if algo.startswith("MD5"):
            same = compute(ALGOS[0], data) == compute(ALGOS[1], data)
            self.lbl_note.setText("So sanh MD5 tu cai dat voi thu vien: " + ("KHOP" if same else "KHAC"))
        else:
            self.lbl_note.setText("")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HashWindow()
    window.show()
    sys.exit(app.exec_())