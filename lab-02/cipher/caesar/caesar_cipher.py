from .alphabet import ALPHABET


class CaesarCipher:
    def __init__(self):
        self.alphabet = ALPHABET

    def _shift(self, text: str, key: int) -> str:
        alphabet_len = len(self.alphabet)
        result = []
        for letter in text.upper():
            if letter in self.alphabet:
                index = (self.alphabet.index(letter) + key) % alphabet_len
                result.append(self.alphabet[index])
            else:
                result.append(letter)
        return "".join(result)

    def encrypt_text(self, text: str, key: int) -> str:
        return self._shift(text, key)

    def decrypt_text(self, text: str, key: int) -> str:
        return self._shift(text, -key)