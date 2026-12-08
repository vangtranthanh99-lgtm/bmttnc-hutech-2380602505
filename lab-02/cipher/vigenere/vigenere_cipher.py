class VigenereCipher:
    def __init__(self):
        pass

    def _process(self, text, key, direction):
        result = ""
        key_index = 0
        for char in text:
            if char.isalpha():
                key_shift = ord(key[key_index % len(key)].upper()) - ord('A')
                base = ord('A') if char.isupper() else ord('a')
                result += chr((ord(char) - base + direction * key_shift) % 26 + base)
                key_index += 1
            else:
                result += char
        return result

    def vigenere_encrypt(self, plain_text, key):
        return self._process(plain_text, key, 1)

    def vigenere_decrypt(self, encrypted_text, key):
        return self._process(encrypted_text, key, -1)