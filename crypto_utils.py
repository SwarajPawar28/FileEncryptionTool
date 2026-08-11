import os
import base64
import hashlib
from cryptography.fernet import Fernet, InvalidToken


def generate_key_from_password(password):
    password_hash = hashlib.sha256(password.encode()).digest()
    return base64.urlsafe_b64encode(password_hash)


def encrypt_file(file_path, password):
    key = generate_key_from_password(password)
    cipher = Fernet(key)

    # Read original file
    with open(file_path, "rb") as file:
        data = file.read()

    # Encrypt the file data
    encrypted_data = cipher.encrypt(data)

    # Create encrypted filename
    encrypted_file = file_path + ".enc"

    # Write encrypted data to new file
    with open(encrypted_file, "wb") as file:
        file.write(encrypted_data)

    # Delete original file only after successful encryption
    os.remove(file_path)

    return encrypted_file


def decrypt_file(file_path, password):
    key = generate_key_from_password(password)
    cipher = Fernet(key)

    # Read encrypted file
    with open(file_path, "rb") as file:
        encrypted_data = file.read()

    try:
        # Decrypt the data
        decrypted_data = cipher.decrypt(encrypted_data)

    except InvalidToken:
        raise ValueError("Incorrect password or corrupted file.")

    # Remove .enc from filename
    if file_path.endswith(".enc"):
        decrypted_file = file_path[:-4]
    else:
        decrypted_file = file_path + ".decrypted"

    # Write decrypted data to original filename
    with open(decrypted_file, "wb") as file:
        file.write(decrypted_data)

    # Delete encrypted file only after successful decryption
    os.remove(file_path)

    return decrypted_file