from cryptography.fernet import Fernet

def generate_key(password):
    return Fernet(Fernet.generate_key())

def encrypt_message(message, key):
    return key.encrypt(message.encode())

def decrypt_message(cipher, key):
    return key.decrypt(cipher).decode()

def to_binary(data):
    return ''.join(format(ord(i), '08b') for i in data)

def from_binary(binary_data):
    chars = [binary_data[i:i+8] for i in range(0, len(binary_data), 8)]
    return ''.join(chr(int(char, 2)) for char in chars)