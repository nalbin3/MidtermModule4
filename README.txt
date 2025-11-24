This project shows how to protect data using hashing and encryption. The program takes a message from the user, creates a SHA-256 hash of it, encrypts it with AES-GCM, then decrypts it and checks the hash again to make sure nothing changed.

How it supports the CIA triad

Confidentiality:
The message is encrypted using AES-GCM with a strong, randomly generated 256-bit key. Without that key, no one can read the encrypted data.

Integrity:
The program creates a SHA-256 hash of the message before and after encryption. If even one character changed, the hashes wouldn’t match. AES-GCM also has built-in integrity protection, so any tampering breaks decryption automatically.

Availability:
As long as the user keeps the key safe, the message can always be decrypted later. The program is simple to run and doesn’t require anything special to access the data again.

Entropy and key generation

The program uses Python’s secrets module to create random keys and nonces. This randomness (entropy) is important because predictable keys are easy to crack. High-entropy values make the encryption strong and secure. Each run of the program generates fresh, unpredictable values so the security doesn’t depend on guessable or repeated keys.