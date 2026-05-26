from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.PublicKey import RSA
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad

import base64


# ============================================
# HYBRID ENCRYPTION
# ============================================

def hybrid_encrypt(message):

    # GENERATE AES KEY
    aes_key = get_random_bytes(32)

    # AES ENCRYPTION
    aes_cipher = AES.new(
        aes_key,
        AES.MODE_CBC
    )

    encrypted_message = aes_cipher.encrypt(
        pad(message.encode(), AES.block_size)
    )

    # LOAD RSA PUBLIC KEY
    with open("public.pem", "rb") as file:

        public_key = RSA.import_key(
            file.read()
        )

    # RSA ENCRYPT AES KEY
    rsa_cipher = PKCS1_OAEP.new(
        public_key
    )

    encrypted_aes_key = rsa_cipher.encrypt(
        aes_key
    )

    # COMBINE EVERYTHING
    final_data = (
        encrypted_aes_key +
        aes_cipher.iv +
        encrypted_message
    )

    return base64.b64encode(
        final_data
    ).decode()


# ============================================
# HYBRID DECRYPTION
# ============================================

def hybrid_decrypt(ciphertext):

    raw_data = base64.b64decode(
        ciphertext
    )

    # EXTRACT RSA ENCRYPTED AES KEY
    encrypted_aes_key = raw_data[:256]

    # EXTRACT IV
    iv = raw_data[256:272]

    # EXTRACT AES ENCRYPTED MESSAGE
    encrypted_message = raw_data[272:]

    # LOAD RSA PRIVATE KEY
    with open("private.pem", "rb") as file:

        private_key = RSA.import_key(
            file.read()
        )

    # RSA DECRYPT AES KEY
    rsa_cipher = PKCS1_OAEP.new(
        private_key
    )

    aes_key = rsa_cipher.decrypt(
        encrypted_aes_key
    )

    # AES DECRYPT MESSAGE
    aes_cipher = AES.new(
        aes_key,
        AES.MODE_CBC,
        iv
    )

    decrypted_message = unpad(
        aes_cipher.decrypt(encrypted_message),
        AES.block_size
    )

    return decrypted_message.decode()