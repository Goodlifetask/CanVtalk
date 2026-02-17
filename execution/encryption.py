"""
End-to-end encryption using libsodium (PyNaCl).
"""
import nacl.secret
import nacl.utils
import nacl.encoding
from typing import Tuple
import base64
from config import settings


class EncryptionService:
    """Handle end-to-end encryption for messages and sensitive data."""
    
    def __init__(self):
        # Master encryption key from settings (should be 32 bytes, base64 encoded)
        self.master_key = base64.b64decode(settings.ENCRYPTION_KEY)
    
    def generate_session_key(self) -> bytes:
        """
        Generate a new session-specific encryption key.
        
        Returns:
            32-byte encryption key
        """
        return nacl.utils.random(nacl.secret.SecretBox.KEY_SIZE)
    
    def encrypt(self, plaintext: str, key: bytes) -> str:
        """
        Encrypt plaintext using the provided key.
        
        Args:
            plaintext: Text to encrypt
            key: 32-byte encryption key
            
        Returns:
            Base64-encoded encrypted data (includes nonce)
        """
        box = nacl.secret.SecretBox(key)
        plaintext_bytes = plaintext.encode('utf-8')
        encrypted = box.encrypt(plaintext_bytes)
        return base64.b64encode(encrypted).decode('utf-8')
    
    def decrypt(self, ciphertext: str, key: bytes) -> str:
        """
        Decrypt ciphertext using the provided key.
        
        Args:
            ciphertext: Base64-encoded encrypted data
            key: 32-byte encryption key
            
        Returns:
            Decrypted plaintext
        """
        box = nacl.secret.SecretBox(key)
        ciphertext_bytes = base64.b64decode(ciphertext.encode('utf-8'))
        decrypted = box.decrypt(ciphertext_bytes)
        return decrypted.decode('utf-8')
    
    def encrypt_with_master_key(self, plaintext: str) -> str:
        """
        Encrypt using the master key (for non-session data).
        
        Args:
            plaintext: Text to encrypt
            
        Returns:
            Base64-encoded encrypted data
        """
        return self.encrypt(plaintext, self.master_key)
    
    def decrypt_with_master_key(self, ciphertext: str) -> str:
        """
        Decrypt using the master key.
        
        Args:
            ciphertext: Base64-encoded encrypted data
            
        Returns:
            Decrypted plaintext
        """
        return self.decrypt(ciphertext, self.master_key)
    
    def generate_key_pair(self) -> Tuple[str, str]:
        """
        Generate a public/private key pair for key exchange.
        
        Returns:
            Tuple of (public_key_b64, private_key_b64)
        """
        from nacl.public import PrivateKey
        
        private_key = PrivateKey.generate()
        public_key = private_key.public_key
        
        private_key_b64 = base64.b64encode(bytes(private_key)).decode('utf-8')
        public_key_b64 = base64.b64encode(bytes(public_key)).decode('utf-8')
        
        return (public_key_b64, private_key_b64)
    
    def derive_shared_secret(
        self, 
        private_key_b64: str, 
        public_key_b64: str
    ) -> bytes:
        """
        Derive shared secret from private and public keys (Diffie-Hellman).
        
        Args:
            private_key_b64: Base64-encoded private key
            public_key_b64: Base64-encoded public key
            
        Returns:
            32-byte shared secret
        """
        from nacl.public import PrivateKey, PublicKey, Box
        
        private_key = PrivateKey(base64.b64decode(private_key_b64))
        public_key = PublicKey(base64.b64decode(public_key_b64))
        
        box = Box(private_key, public_key)
        # Use the shared key from the box
        return bytes(box)[:32]  # First 32 bytes as shared secret


# Global instance
encryption_service = EncryptionService()
