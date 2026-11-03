from encryption import encrypt, get_key
from decryption import decrypt

key = get_key()
message = input("Enter your message: ")

secret = encrypt(message, key)
print("Encrypted:", secret)

original = decrypt(secret, key)
print("Decrypted:", original)
