import math

# Bang dich bit va hang so K theo dung dac ta MD5 (RFC 1321)
S = [7, 12, 17, 22] * 4 + [5, 9, 14, 20] * 4 + [4, 11, 16, 23] * 4 + [6, 10, 15, 21] * 4
K = [int(abs(math.sin(i + 1)) * 2**32) & 0xFFFFFFFF for i in range(64)]


def left_rotate(value, shift):
    return ((value << shift) | (value >> (32 - shift))) & 0xFFFFFFFF


def md5(message):
    # Khoi tao cac bien ban dau
    a0 = 0x67452301
    b0 = 0xEFCDAB89
    c0 = 0x98BADCFE
    d0 = 0x10325476

    # Tien xu ly: them bit 1, them 0 cho den khi dai = 56 (mod 64), them do dai goc (bit)
    original_bit_length = (len(message) * 8) & 0xFFFFFFFFFFFFFFFF
    message += b'\x80'
    while len(message) % 64 != 56:
        message += b'\x00'
    message += original_bit_length.to_bytes(8, 'little')

    # Chia thanh cac block 512-bit
    for i in range(0, len(message), 64):
        block = message[i:i + 64]
        words = [int.from_bytes(block[j:j + 4], 'little') for j in range(0, 64, 4)]

        a, b, c, d = a0, b0, c0, d0

        # Vong lap chinh cua thuat toan MD5
        for j in range(64):
            if j < 16:
                f = (b & c) | (~b & d)
                g = j
            elif j < 32:
                f = (d & b) | (~d & c)
                g = (5 * j + 1) % 16
            elif j < 48:
                f = b ^ c ^ d
                g = (3 * j + 5) % 16
            else:
                f = c ^ (b | (~d & 0xFFFFFFFF))
                g = (7 * j) % 16

            f = (f + a + K[j] + words[g]) & 0xFFFFFFFF
            a = d
            d = c
            c = b
            b = (b + left_rotate(f, S[j])) & 0xFFFFFFFF

        a0 = (a0 + a) & 0xFFFFFFFF
        b0 = (b0 + b) & 0xFFFFFFFF
        c0 = (c0 + c) & 0xFFFFFFFF
        d0 = (d0 + d) & 0xFFFFFFFF

    # Ket qua la 4 tu 32-bit viet theo little-endian
    return ''.join(x.to_bytes(4, 'little').hex() for x in (a0, b0, c0, d0))


if __name__ == "__main__":
    input_string = input("Nhap chuoi can bam: ")
    md5_hash = md5(input_string.encode('utf-8'))
    print("Ma bam MD5 cua chuoi '{}' la: {}".format(input_string, md5_hash))