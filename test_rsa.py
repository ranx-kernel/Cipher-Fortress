from encryption.rsa_cipher import (
    generate_keys,
    encrypt_rsa,
    decrypt_rsa
)

# GENERATE KEYS
generate_keys()

message = "Hello RSA Encryption"

# ENCRYPT
encrypted = encrypt_rsa(message)

print("Encrypted:")
print(encrypted)

# DECRYPT
decrypted = decrypt_rsa(encrypted)

print("\nDecrypted:")
print(decrypted)