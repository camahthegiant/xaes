#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
from Crypto.Cipher import AES
from Crypto.Hash import SHA256
from Crypto.Protocol.KDF import PBKDF2
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes


def derive_key(password, salt):
    # Ajustado a 10,000 iteraciones para compatibilidad con OpenSSL
    key_iv = PBKDF2(password.encode(), salt, dkLen=32, count=10000, hmac_hash_module=SHA256)
    return key_iv[:16], key_iv[16:32]  # clave (16 bytes), IV (16 bytes)


def encrypt(data, password):
    salt = get_random_bytes(8)
    key, iv = derive_key(password, salt)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    # Asegurar que el padding se aplica correctamente
    padded_data = pad(data, AES.block_size)
    ct_bytes = cipher.encrypt(padded_data)
    return b'Salted__' + salt + ct_bytes


def decrypt(data, password):
    if not data.startswith(b'Salted__'):
        raise ValueError("Formato incompatible: falta cabecera OpenSSL 'Salted__'")

    salt = data[8:16]
    ct = data[16:]
    key, iv = derive_key(password, salt)

    try:
        cipher = AES.new(key, AES.MODE_CBC, iv)
        decrypted = cipher.decrypt(ct)
        # Eliminar padding con verificación estricta
        return unpad(decrypted, AES.block_size)
    except ValueError as e:
        raise ValueError(f"Error de padding: {str(e)}. Verifica la contraseña o integridad del archivo")


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ['-e', '-d']:
        print("Uso: xaes.py -e|-d 'contraseña'", file=sys.stderr)
        sys.exit(1)

    mode = sys.argv[1]
    password = sys.argv[2]

    try:
        data = sys.stdin.buffer.read()
        if mode == '-e':
            result = encrypt(data, password)
        else:
            result = decrypt(data, password)
        sys.stdout.buffer.write(result)
    except Exception as e:
        print(f"ERROR: {str(e)}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()