class PlayFairCipher:
    def __init__(self):
        pass

    def create_playfair_matrix(self, key):
        key = key.upper().replace("J", "I")
        letters = []
        for char in key + "ABCDEFGHIKLMNOPQRSTUVWXYZ":
            if char.isalpha() and char not in letters:
                letters.append(char)
        return [letters[i:i + 5] for i in range(0, 25, 5)]

    def find_letter_coords(self, matrix, letter):
        for row in range(5):
            for col in range(5):
                if matrix[row][col] == letter:
                    return row, col

    def _prepare(self, text):
        text = "".join(c for c in text.upper().replace("J", "I") if c.isalpha())
        pairs, i = [], 0
        while i < len(text):
            a = text[i]
            if i + 1 < len(text) and text[i + 1] != a:
                pairs.append(a + text[i + 1])
                i += 2
            else:
                pairs.append(a + "X")
                i += 1
        return pairs

    def _convert_pair(self, matrix, pair, shift):
        r1, c1 = self.find_letter_coords(matrix, pair[0])
        r2, c2 = self.find_letter_coords(matrix, pair[1])
        if r1 == r2:
            return matrix[r1][(c1 + shift) % 5] + matrix[r2][(c2 + shift) % 5]
        if c1 == c2:
            return matrix[(r1 + shift) % 5][c1] + matrix[(r2 + shift) % 5][c2]
        return matrix[r1][c2] + matrix[r2][c1]

    def playfair_encrypt(self, plain_text, matrix):
        return "".join(self._convert_pair(matrix, p, 1) for p in self._prepare(plain_text))

    def playfair_decrypt(self, cipher_text, matrix):
        cipher_text = "".join(c for c in cipher_text.upper() if c.isalpha())
        pairs = [cipher_text[i:i + 2] for i in range(0, len(cipher_text) - 1, 2)]
        text = "".join(self._convert_pair(matrix, p, -1) for p in pairs)
        result = []
        for i, char in enumerate(text):
            if char == "X" and 0 < i < len(text) - 1 and text[i - 1] == text[i + 1]:
                continue
            result.append(char)
        if result and result[-1] == "X":
            result.pop()
        return "".join(result)