class TranspositionCipher:
    def __init__(self):
        pass

    def encrypt(self, text, key):
        return "".join(text[col::key] for col in range(key))

    def decrypt(self, text, key):
        n = len(text)
        rows = -(-n // key)
        full_cols = n % key or key
        lengths = [rows if c < full_cols else rows - 1 for c in range(key)]
        columns, pos = [], 0
        for length in lengths:
            columns.append(text[pos:pos + length])
            pos += length
        result = []
        for row in range(rows):
            for col in range(key):
                if row < len(columns[col]):
                    result.append(columns[col][row])
        return "".join(result)