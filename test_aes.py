from encryption.aes_cipher import encrypt_aes, decrypt_aes
from Crypto.Random import get_random_bytes

key = get_random_bytes(32)

message = "Hello Cipher Fortress"

cipher = encrypt_aes(message, key)
plain = decrypt_aes(cipher, key)

print("Encrypted:", cipher)
print("Decrypted:", plain)