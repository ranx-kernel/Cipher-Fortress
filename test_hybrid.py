from encryption.hybrid_cipher import (
    hybrid_encrypt,
    hybrid_decrypt
)

message = "Hybrid Encryption Activated"

# ENCRYPT
encrypted = hybrid_encrypt(message)

print("Encrypted:")
print(encrypted)

# DECRYPT
decrypted = hybrid_decrypt(encrypted)

print("\nDecrypted:")
print(decrypted)