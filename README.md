# xaes

Herramienta de línea de comandos en Python para cifrar y descifrar datos con AES-128-CBC, derivando la clave y el IV con PBKDF2-HMAC-SHA256 a partir de una contraseña. Desarrollada para la asignatura de Seguridad Informática.

Genera y lee el mismo formato que `openssl enc`: cabecera `Salted__` seguida de un salt de 8 bytes y el texto cifrado.

## Uso

```bash
pip install pycryptodome

# Cifrar
python3 xaes.py -e "mi_contraseña" < entrada.txt > salida.enc

# Descifrar
python3 xaes.py -d "mi_contraseña" < salida.enc > salida.txt
```

## Compatibilidad con OpenSSL

El formato de salida es compatible con OpenSSL, por lo que puede descifrarse (o cifrarse) indistintamente con cualquiera de las dos herramientas:

```bash
openssl enc -aes-128-cbc -d -pbkdf2 -iter 10000 -pass pass:mi_contraseña -in salida.enc
```

## Detalles de implementación

- **Derivación de clave**: PBKDF2-HMAC-SHA256, 10.000 iteraciones, salt aleatorio de 8 bytes, 32 bytes derivados (16 para la clave AES-128, 16 para el IV).
- **Cifrado**: AES-128 en modo CBC con padding PKCS#7.
- **Errores**: si la cabecera `Salted__` no está presente, o el padding no es válido tras descifrar (contraseña incorrecta o datos corruptos), se informa el error de forma explícita en lugar de fallar en silencio.

---

# xaes

Python command-line tool to encrypt and decrypt data with AES-128-CBC, deriving the key and IV with PBKDF2-HMAC-SHA256 from a password. Built for the Information Security course.

Produces and reads the same format as `openssl enc`: a `Salted__` header followed by an 8-byte salt and the ciphertext.

## Usage

```bash
pip install pycryptodome

# Encrypt
python3 xaes.py -e "my_password" < input.txt > output.enc

# Decrypt
python3 xaes.py -d "my_password" < output.enc > output.txt
```

## OpenSSL compatibility

The output format is OpenSSL-compatible, so either tool can decrypt (or encrypt) what the other produced:

```bash
openssl enc -aes-128-cbc -d -pbkdf2 -iter 10000 -pass pass:my_password -in output.enc
```

## Implementation details

- **Key derivation**: PBKDF2-HMAC-SHA256, 10,000 iterations, random 8-byte salt, 32 derived bytes (16 for the AES-128 key, 16 for the IV).
- **Encryption**: AES-128 in CBC mode with PKCS#7 padding.
- **Errors**: a missing `Salted__` header, or invalid padding after decryption (wrong password or corrupted data), is reported explicitly instead of failing silently.
