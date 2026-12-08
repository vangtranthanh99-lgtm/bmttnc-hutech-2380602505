from flask import Flask, render_template, request
from cipher.caesar import CaesarCipher
from cipher.vigenere import VigenereCipher
from cipher.railfence import RailFenceCipher
from cipher.playfair import PlayFairCipher
from cipher.transposition import TranspositionCipher

app = Flask(__name__)


# router routes for home page
@app.route("/")
def home():
    return render_template('index.html')


# router routes for caesar cipher
@app.route("/caesar")
def caesar():
    return render_template('caesar.html')


@app.route("/encrypt", methods=['POST'])
def caesar_encrypt():
    text = request.form['inputPlainText']
    key = int(request.form['inputKeyPlain'])
    Caesar = CaesarCipher()
    encrypted_text = Caesar.encrypt_text(text, key)
    return f"text: {text}<br/>key: {key}<br/>encrypted text: {encrypted_text}"


@app.route("/decrypt", methods=['POST'])
def caesar_decrypt():
    text = request.form['inputCipherText']
    key = int(request.form['inputKeyCipher'])
    Caesar = CaesarCipher()
    decrypted_text = Caesar.decrypt_text(text, key)
    return f"text: {text}<br/>key: {key}<br/>decrypted text: {decrypted_text}"


# ===== Bai mo rong: trang web chung cho 5 loai mat ma =====
vigenere = VigenereCipher()
railfence = RailFenceCipher()
playfair = PlayFairCipher()
transposition = TranspositionCipher()
caesar_obj = CaesarCipher()

CIPHERS = {
    "caesar": ("Caesar Cipher", "số nguyên, ví dụ 3",
               lambda t, k: caesar_obj.encrypt_text(t, int(k)),
               lambda t, k: caesar_obj.decrypt_text(t, int(k))),
    "vigenere": ("Vigenère Cipher", "chuỗi chữ cái, ví dụ KEY",
                 lambda t, k: vigenere.vigenere_encrypt(t, k),
                 lambda t, k: vigenere.vigenere_decrypt(t, k)),
    "railfence": ("Rail Fence Cipher", "số hàng, ví dụ 3",
                  lambda t, k: railfence.rail_fence_encrypt(t, int(k)),
                  lambda t, k: railfence.rail_fence_decrypt(t, int(k))),
    "playfair": ("Playfair Cipher", "từ khóa, ví dụ MONARCHY",
                 lambda t, k: playfair.playfair_encrypt(t, playfair.create_playfair_matrix(k)),
                 lambda t, k: playfair.playfair_decrypt(t, playfair.create_playfair_matrix(k))),
    "transposition": ("Transposition Cipher", "số cột, ví dụ 4",
                      lambda t, k: transposition.encrypt(t, int(k)),
                      lambda t, k: transposition.decrypt(t, int(k))),
}


@app.route("/cipher/<name>", methods=["GET", "POST"])
def cipher_page(name):
    if name not in CIPHERS:
        return "Không tìm thấy loại mật mã này", 404
    title, key_hint, enc, dec = CIPHERS[name]
    text = key = result = error = None
    mode = "encrypt"
    if request.method == "POST":
        mode = request.form["mode"]
        text = request.form["text"]
        key = request.form["key"]
        try:
            result = enc(text, key) if mode == "encrypt" else dec(text, key)
        except (ValueError, ZeroDivisionError, IndexError, TypeError):
            error = "Khóa hoặc dữ liệu nhập không hợp lệ."
    return render_template("cipher.html", title=title, key_hint=key_hint,
                           mode=mode, text=text, key=key, result=result, error=error)


# main function
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050, debug=True)