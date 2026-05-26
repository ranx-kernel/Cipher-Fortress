from cryptography.fernet import Fernet


# ==========================================
# GENERATE SECRET KEY
# ==========================================

def generate_key():

    return Fernet.generate_key()


# ==========================================
# SAVE KEY
# ==========================================

def save_key(key):

    with open("secret.key", "wb") as key_file:

        key_file.write(key)


# ==========================================
# LOAD KEY
# ==========================================

def load_key():

    with open("secret.key", "rb") as key_file:

        return key_file.read()


# ==========================================
# ENCRYPT FILE
# ==========================================

def encrypt_file(file_path, key):

    fernet = Fernet(key)

    with open(file_path, "rb") as file:

        original = file.read()

    encrypted = fernet.encrypt(original)

    encrypted_file = file_path + ".enc"

    with open(encrypted_file, "wb") as enc_file:

        enc_file.write(encrypted)

    return encrypted_file


# ==========================================
# DECRYPT FILE
# ==========================================

def decrypt_file(file_path, key):

    fernet = Fernet(key)

    with open(file_path, "rb") as enc_file:

        encrypted = enc_file.read()

    decrypted = fernet.decrypt(encrypted)

    decrypted_file = file_path.replace(".enc", "_decrypted")

    with open(decrypted_file, "wb") as dec_file:

        dec_file.write(decrypted)

    return decrypted_file