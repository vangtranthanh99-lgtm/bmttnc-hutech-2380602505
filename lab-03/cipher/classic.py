import math


def _letters(text):
    return [ch for ch in text if ch.isascii() and ch.isalpha()]


def _int_key(key, minimum=2):
    try:
        k = int(str(key).strip())
    except ValueError:
        raise ValueError('Key phai la so nguyen')
    if k < minimum:
        raise ValueError('Key phai >= %d' % minimum)
    return k


# ---------------- Vigenere ----------------
def _vigenere(text, key, sign):
    shifts = [ord(ch.upper()) - 65 for ch in _letters(key)]
    if not shifts:
        raise ValueError('Key phai chua chu cai A-Z')
    out = []
    i = 0
    for ch in text:
        if ch.isascii() and ch.isalpha():
            base = 65 if ch.isupper() else 97
            out.append(chr((ord(ch) - base + sign * shifts[i % len(shifts)]) % 26 + base))
            i += 1
        else:
            out.append(ch)
    return ''.join(out)


def vigenere_encrypt(text, key):
    return _vigenere(text, key, 1)


def vigenere_decrypt(text, key):
    return _vigenere(text, key, -1)


# ---------------- Rail Fence ----------------
def _rail_pattern(n, rails):
    pattern = []
    r, d = 0, 1
    for _ in range(n):
        pattern.append(r)
        if r == 0:
            d = 1
        elif r == rails - 1:
            d = -1
        r += d
    return pattern


def railfence_encrypt(text, key):
    rails = _int_key(key)
    if rails >= len(text):
        return text
    fence = [[] for _ in range(rails)]
    for ch, r in zip(text, _rail_pattern(len(text), rails)):
        fence[r].append(ch)
    return ''.join(''.join(row) for row in fence)


def railfence_decrypt(text, key):
    rails = _int_key(key)
    if rails >= len(text):
        return text
    pattern = _rail_pattern(len(text), rails)
    rows = []
    idx = 0
    for r in range(rails):
        c = pattern.count(r)
        rows.append(list(text[idx:idx + c]))
        idx += c
    pos = [0] * rails
    out = []
    for r in pattern:
        out.append(rows[r][pos[r]])
        pos[r] += 1
    return ''.join(out)


# ---------------- Playfair ----------------
def _pf_matrix(key):
    letters = [c.upper() for c in _letters(key)]
    if not letters:
        raise ValueError('Key phai chua chu cai A-Z')
    seq = []
    for ch in letters + list('ABCDEFGHIKLMNOPQRSTUVWXYZ'):
        ch = 'I' if ch == 'J' else ch
        if ch not in seq:
            seq.append(ch)
    return seq


def _pf_clean(text):
    return ['I' if c.upper() == 'J' else c.upper() for c in _letters(text)]


def _pf_pair(a, b, m, s):
    ra, ca = divmod(m.index(a), 5)
    rb, cb = divmod(m.index(b), 5)
    if ra == rb:
        return m[ra * 5 + (ca + s) % 5] + m[rb * 5 + (cb + s) % 5]
    if ca == cb:
        return m[((ra + s) % 5) * 5 + ca] + m[((rb + s) % 5) * 5 + cb]
    return m[ra * 5 + cb] + m[rb * 5 + ca]


def playfair_encrypt(text, key):
    m = _pf_matrix(key)
    t = _pf_clean(text)
    out = []
    i = 0
    while i < len(t):
        a = t[i]
        b = t[i + 1] if i + 1 < len(t) else None
        if b is None or a == b:
            b = 'X' if a != 'X' else 'Q'
            i += 1
        else:
            i += 2
        out.append(_pf_pair(a, b, m, 1))
    return ''.join(out)


def playfair_decrypt(text, key):
    m = _pf_matrix(key)
    t = _pf_clean(text)
    if len(t) % 2:
        raise ValueError('Ciphertext Playfair phai co so chu cai chan')
    return ''.join(_pf_pair(t[i], t[i + 1], m, -1) for i in range(0, len(t), 2))


# ---------------- Transposition ----------------
def transposition_encrypt(text, key):
    k = _int_key(key)
    return ''.join(text[col::k] for col in range(k))


def transposition_decrypt(text, key):
    k = _int_key(key)
    cols = math.ceil(len(text) / k)
    if cols == 0:
        return text
    shaded = cols * k - len(text)
    plain = [''] * cols
    col = row = 0
    for ch in text:
        plain[col] += ch
        col += 1
        if col == cols or (col == cols - 1 and row >= k - shaded):
            col = 0
            row += 1
    return ''.join(plain)