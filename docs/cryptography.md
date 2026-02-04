# Password Manager Cryptography Overview

This document outlines the cryptographic design of the Password Manager, emphasizing **security best practices**, **key management**, and **data integrity**.

---

## 1. Master Key & Key Derivation

- The master password is never stored in plaintext.
- A **master key** is derived from the user's master password using a **Key Derivation Function (KDF)**:
  - Recommended: `PBKDF2` or `Argon2id`
  - High iteration count (e.g., 100,000+) to slow brute-force attacks.
- Salt:
  - A unique, random salt is used per vault.
  - Stored alongside encrypted vault metadata.

---

## 2. Encryption

- **Symmetric encryption** is used for vault data.
  - Algorithm: `AES-256-GCM` (authenticated encryption with associated data)
  - Ensures:
    - Confidentiality
    - Integrity
    - Authenticity
- Vault entries (service credentials) are encrypted individually.
- Nonce/IV:
  - Random per encryption operation
  - Stored with ciphertext for decryption

---

## 3. Integrity & Authentication

- **Authenticated encryption** prevents silent tampering.
- Additional **HMAC** verification can be applied to metadata.
- Tamper detection:
  - On decryption, integrity verification is performed.
  - Raises an exception if vault is altered.

---

## 4. Key Management

- Master key never leaves memory in plaintext longer than necessary.
- Key rotation supported:
  - Existing vault can be re-encrypted with a new master password.
- Ephemeral keys used for session encryption are discarded after use.

---

## 5. Randomness

- Cryptographically secure randomness is used for:
  - Salt generation
  - Nonce/IV
  - Temporary session keys
- Python source: `secrets` or `os.urandom`

---

## 6. Data in Memory

- Sensitive data in memory is cleared when no longer needed.
- Avoid accidental logging of plaintext credentials.

---

## 7. Recommended Security Practices

- Use strong, unique master passwords.
- Backup vaults in encrypted form.
- Enable brute-force protection to prevent repeated password guesses.

```

```
