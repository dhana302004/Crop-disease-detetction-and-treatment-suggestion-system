import os
from aes_encryption import decrypt_file

ENCRYPTED_DIR = 'encrypted'
OUTPUT_FILE = 'decrypted_test_image.jpg'

def test_decryption():
    # 1. Check if encrypted folder has files
    if not os.path.exists(ENCRYPTED_DIR):
        print("No encrypted folder found.")
        return

    files = [f for f in os.listdir(ENCRYPTED_DIR) if f.endswith('.enc')]
    if not files:
        print("No encrypted files found to test.")
        return

    # 2. Pick the most recent file
    latest_file = files[-1]
    encrypted_path = os.path.join(ENCRYPTED_DIR, latest_file)
    print(f"Testing decryption on: {latest_file}")

    # 3. Decrypt
    try:
        with open(encrypted_path, 'rb') as f:
            encrypted_data = f.read()
            
        decrypted_data = decrypt_file(encrypted_data)
        
        # 4. Save to verify
        with open(OUTPUT_FILE, 'wb') as f:
            f.write(decrypted_data)
            
        print(f"Success! Decrypted image saved as '{OUTPUT_FILE}'.")
        print("You can open this file to verify the encryption/decryption process works.")
        
    except Exception as e:
        print(f"Decryption failed: {e}")

if __name__ == "__main__":
    test_decryption()
