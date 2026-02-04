import base64
from stegano import lsb
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

class StegnoBackend:
    
    @staticmethod
    def _get_key(password):
        """Generates a secure 32-byte key from the user's password."""
        salt = b'salt_'  # In a real app, salt should be random and stored
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=100000,
        )
        return base64.urlsafe_b64encode(kdf.derive(password.encode()))

    @staticmethod
    def encrypt_and_hide(image_path, message, password, save_path):
        """Encrypts the message and hides it inside the image."""
        try:
            # Step 1: Generate Key & Encrypt Message
            key = StegnoBackend._get_key(password)
            f = Fernet(key)
            encrypted_msg_bytes = f.encrypt(message.encode())
            
            # Step 2: Hide the encrypted string into the image
            # We decode bytes to string because lsb.hide expects string
            secret_image = lsb.hide(image_path, encrypted_msg_bytes.decode())
            
            # Step 3: Save the new image
            secret_image.save(save_path)
            return True, "Message hidden successfully!"
        
        except Exception as e:
            return False, str(e)

    @staticmethod
    def decrypt_and_reveal(image_path, password):
        """Extracts hidden data and decrypts it using the password."""
        try:
            # Step 1: Extract hidden data
            encrypted_msg_str = lsb.reveal(image_path)
            
            if not encrypted_msg_str:
                return False, "No hidden message found in this image."

            # Step 2: Decrypt the message
            key = StegnoBackend._get_key(password)
            f = Fernet(key)
            
            try:
                decrypted_msg_bytes = f.decrypt(encrypted_msg_str.encode())
                return True, decrypted_msg_bytes.decode()
            except:
                return False, "WRONG PASSWORD! Cannot decrypt message."
                
        except Exception as e:
            return False, f"Error: {str(e)}"