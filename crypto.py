from cryptography.fernet import Fernet

# Secret key ko load karo
with open("secret.key", "rb") as key_file:
    key = key_file.read()

cipher = Fernet(key)

# Encrypt function
def encrypt_password(password):
    return cipher.encrypt(password.encode()).decode()

# Decrypt function
def decrypt_password(encrypted_password):
    return cipher.decrypt(encrypted_password.encode()).decode()