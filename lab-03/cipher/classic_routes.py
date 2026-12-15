from flask import Blueprint, request, jsonify
from cipher import classic as c

classic_bp = Blueprint('classic', __name__)


def _make(name, enc, dec):
    def encrypt():
        d = request.json
        try:
            return jsonify({'encrypted_message': enc(d['plain_text'], d['key'])})
        except ValueError as e:
            return jsonify({'error': str(e)}), 400

    def decrypt():
        d = request.json
        try:
            return jsonify({'decrypted_message': dec(d['cipher_text'], d['key'])})
        except ValueError as e:
            return jsonify({'error': str(e)}), 400

    classic_bp.add_url_rule('/api/%s/encrypt' % name, endpoint=name + '_encrypt',
                            view_func=encrypt, methods=['POST'])
    classic_bp.add_url_rule('/api/%s/decrypt' % name, endpoint=name + '_decrypt',
                            view_func=decrypt, methods=['POST'])


_make('vigenere', c.vigenere_encrypt, c.vigenere_decrypt)
_make('railfence', c.railfence_encrypt, c.railfence_decrypt)
_make('playfair', c.playfair_encrypt, c.playfair_decrypt)
_make('transposition', c.transposition_encrypt, c.transposition_decrypt)