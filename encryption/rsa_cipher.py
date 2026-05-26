from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

import base64


# ============================================
# GENERATE RSA KEYS
# ============================================

def generate_keys():

    key = RSA.generate(2048)

    private_key = key.export_key()

    public_key = key.publickey().export_key()

    # SAVE PRIVATE KEY
    with open("private.pem", "wb") as private_file:
        private_file.write(private_key)

    # SAVE PUBLIC KEY
    with open("public.pem", "wb") as public_file:
        public_file.write(public_key)

    return (
        public_key.decode(),
        private_key.decode()
    )


# ============================================
# RSA ENCRYPTION
# ============================================

def encrypt_rsa(message):

    with open("public.pem", "rb") as file:

        public_key = RSA.import_key(
            file.read()
        )

    cipher = PKCS1_OAEP.new(
        public_key
    )

    encrypted = cipher.encrypt(
        message.encode()
    )

    return base64.b64encode(
        encrypted
    ).decode()


# ============================================
# RSA DECRYPTION
# ============================================

def decrypt_rsa(ciphertext):

    with open("private.pem", "rb") as file:

        private_key = RSA.import_key(
            file.read()
        )

    cipher = PKCS1_OAEP.new(
        private_key
    )

    decrypted = cipher.decrypt(
        base64.b64decode(ciphertext)
    )

    return decrypted.decode()