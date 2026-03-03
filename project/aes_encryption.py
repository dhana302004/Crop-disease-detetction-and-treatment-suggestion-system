from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
import os

BS = 16
KEY_FILE = 'aes_key.bin'

def get_key():
    if os.path.exists(KEY_FILE):
        with open(KEY_FILE, 'rb') as f:
            return f.read()
    else:
        key = get_random_bytes(16) # AES-128
        with open(KEY_FILE, 'wb') as f:
            f.write(key)
        return key

def encrypt_file(file_path):
    key = get_key()
    cipher = AES.new(key, AES.MODE_CBC)
    ct_bytes = b""
    with open(file_path, 'rb') as f:
        data = f.read()
        ct_bytes = cipher.encrypt(pad(data, BS))
    
    iv = cipher.iv
    
    # Return encrypted data as bytes (iv + ciphertext)
    return iv + ct_bytes

def decrypt_file(encrypted_data):
    key = get_key()
    iv = encrypted_data[:16]
    ct = encrypted_data[16:]
    cipher = AES.new(key, AES.MODE_CBC, iv)
    pt = unpad(cipher.decrypt(ct), BS)
    return pt

def encrypt_text(text):
    key = get_key()
    cipher = AES.new(key, AES.MODE_CBC)
    ct_bytes = cipher.encrypt(pad(text.encode('utf-8'), BS))
    return cipher.iv + ct_bytes

def decrypt_text(encrypted_data):
    try:
        key = get_key()
        iv = encrypted_data[:16]
        ct = encrypted_data[16:]
        cipher = AES.new(key, AES.MODE_CBC, iv)
        pt = unpad(cipher.decrypt(ct), BS)
        return pt.decode('utf-8')
    except Exception as e:
        print(f"Decryption error: {e}")
        return ""
