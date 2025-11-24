#!/usr/bin/env python3

import hashlib
import secrets
import base64
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

# --- Helper functions ---

def sha256_bytes(data: bytes) -> bytes:
    return hashlib.sha256(data).digest()

def b64(x: bytes) -> str:
    return base64.b64encode(x).decode()

def ub64(x: str) -> bytes:
    return base64.b64decode(x.encode())


# --- Main program ---

print("=== Simple Crypto Demo ===")
message = input("Enter a message to protect: ").encode()

# 1. Hash the message
hash_before = sha256_bytes(message)
print("\nSHA-256 hash (before encryption):", b64(hash_before))

# 2. Generate AES key + nonce
key = secrets.token_bytes(32)      # 256-bit AES key
nonce = secrets.token_bytes(12)    # recommended GCM nonce size

# 3. Encrypt with AES-GCM
aes = AESGCM(key)
ciphertext = aes.encrypt(nonce, message, None)

print("\nEncrypted data:")
print("Key (base64):", b64(key))
print("Nonce (base64):", b64(nonce))
print("Ciphertext+Tag (base64):", b64(ciphertext))

# 4. Decrypt
plaintext = aes.decrypt(nonce, ciphertext, None)

# 5. Hash again & compare
hash_after = sha256_bytes(plaintext)
match = secrets.compare_digest(hash_before, hash_after)

print("\nDecrypted message:", plaintext.decode(errors="replace"))
print("SHA-256 hash (after decryption):", b64(hash_after))
print("\nIntegrity check:", "MATCH ✔️" if match else "FAILED ❌")
