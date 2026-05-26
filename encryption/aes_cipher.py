import base64
import hashlib

from Crypto.Cipher import AES
from Crypto.Util.Padding import (
    pad,
    unpad
)

# ============================================
# GENERATE AES KEY
# ============================================

def generate_key(password):

    return hashlib.sha256(
        password.encode()
    ).digest()

# ============================================
# ENCRYPT FUNCTION
# ============================================

def encrypt(message, password):

    key = generate_key(password)

    cipher = AES.new(
        key,
        AES.MODE_CBC
    )

    encrypted_bytes = cipher.encrypt(
        pad(
            message.encode(),
            AES.block_size
        )
    )

    encrypted_data = (
        cipher.iv +
        encrypted_bytes
    )

    return base64.b64encode(
        encrypted_data
    ).decode()

# ============================================
# DECRYPT FUNCTION
# ============================================

def decrypt(encrypted_message, password):

    key = generate_key(password)

    encrypted_data = base64.b64decode(
        encrypted_message
    )

    iv = encrypted_data[:16]

    encrypted_bytes = encrypted_data[16:]

    cipher = AES.new(
        key,
        AES.MODE_CBC,
        iv
    )

    decrypted = unpad(
        cipher.decrypt(encrypted_bytes),
        AES.block_size
    )

    return decrypted.decode()