class RailFenceCipher:
    def __init__(self):
        pass

    def _pattern(self, length, num_rails):
        pattern = []
        rail, step = 0, 1
        for _ in range(length):
            pattern.append(rail)
            if rail == 0:
                step = 1
            elif rail == num_rails - 1:
                step = -1
            rail += step
        return pattern

    def rail_fence_encrypt(self, plain_text, num_rails):
        if num_rails <= 1:
            return plain_text
        pattern = self._pattern(len(plain_text), num_rails)
        rails = [[] for _ in range(num_rails)]
        for char, rail in zip(plain_text, pattern):
            rails[rail].append(char)
        return "".join("".join(rail) for rail in rails)

    def rail_fence_decrypt(self, cipher_text, num_rails):
        if num_rails <= 1:
            return cipher_text
        pattern = self._pattern(len(cipher_text), num_rails)
        order = sorted(range(len(cipher_text)), key=lambda i: pattern[i])
        result = [""] * len(cipher_text)
        for position, char in zip(order, cipher_text):
            result[position] = char
        return "".join(result)