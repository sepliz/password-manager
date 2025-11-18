from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os

def encrypt_password(plaintext: str):
    key = os.environ.get("AES_KEY")
    if not key:
        key = AESGCM.generate_key(bit_length=256)
    else:
        key = key.encode()
    
    aesgcm = AESGCM(key)
    nonce = os.urandom(12)
    ciphertext = aesgcm.encrypt(nonce, plaintext.encode(), None)

    return ciphertext, nonce

def decrypt_password(ciphertext: bytes, nonce: bytes):

    key = os.environ.get("AES_KEY")
    if not key:
        raise ValueError("AES_KEY is not set in environment variables")
    key = key.encode()

    aesgcm = AESGCM(key)
    plaintext = aesgcm.decrypt(nonce, ciphertext, None)

    return plaintext.decode()