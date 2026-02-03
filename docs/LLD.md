# 🔐 Password Manager – Low-Level Design (LLD)

## 🎯 Goal

Design a **secure password manager** that:

- Stores credentials **encrypted at rest**
- Allows **safe retrieval** after authentication
- Protects against **data breaches, memory scraping, brute force, and replay attacks**
- Follows **modern cryptographic best practices**

---

## 🧱 Core Principles

1. **Zero-Knowledge Architecture**
   - The system **never sees plaintext passwords**
   - Encryption & decryption happen locally

2. **Strong Cryptography**
   - AES-256 (symmetric encryption)
   - PBKDF2 / Argon2 (key derivation)
   - HMAC for integrity

3. **Least Privilege**
   - Keys exist in memory **only when needed**
   - Automatic memory cleanup

4. **Defense in Depth**
   - Multiple layers of protection
   - Tamper detection
   - Rate limiting and lockouts

---

## 🧩 High-Level Components

```
┌──────────────┐
│  User Input  │
└──────┬───────┘
       ↓
┌──────────────┐
│ Auth Manager │
└──────┬───────┘
       ↓
┌──────────────┐
│ Key Manager  │
└──────┬───────┘
       ↓
┌──────────────┐
│ Crypto Engine│
└──────┬───────┘
       ↓
┌──────────────┐
│ Secure Store │
└──────────────┘
```

---

## 🧠 Component-Level LLD

---

## 1⃣ Authentication Manager

### Responsibility

- Verifies **master password**
- Prevents brute-force attacks

### Internal Data

- Password hash (never plaintext)
- Salt
- Failed attempt counter
- Lockout timestamp

### Behavior

- Master password → key derivation
- Compare derived hash with stored hash
- Enforce:
  - Exponential backoff
  - Temporary lockouts

### Security Notes

- Hash using **Argon2id**
- Constant-time comparison
- No password logging

---

## 2⃣ Key Management Module

### Responsibility

- Derive and manage encryption keys

### Key Types

| Key            | Purpose                      |
| -------------- | ---------------------------- |
| Master Key     | Derived from master password |
| Encryption Key | Encrypt vault entries        |
| HMAC Key       | Verify data integrity        |

### Flow

1. User enters master password
2. Apply KDF → Master Key
3. Derive sub-keys using HKDF
4. Store keys in memory only

### Security Notes

- Keys wiped after session ends
- No persistent key storage
- Separate keys for encryption and integrity

---

## 3⃣ Cryptography Engine

### Responsibility

- Encrypt / decrypt passwords securely

### Algorithms

| Purpose    | Algorithm       |
| ---------- | --------------- |
| Encryption | AES-256-GCM     |
| Integrity  | GCM Auth Tag    |
| KDF        | Argon2 / PBKDF2 |
| Randomness | CSPRNG          |

### Encryption Flow

1. Generate random IV
2. Encrypt password
3. Attach auth tag
4. Return encrypted blob

### Decryption Flow

1. Validate auth tag
2. Decrypt ciphertext
3. Return plaintext (in memory only)

### Security Notes

- Unique IV per entry
- Authenticated encryption (AEAD)
- Fail fast on tampering

---

## 4⃣ Secure Storage Layer

### Responsibility

- Persist encrypted vault data

### Storage Format (Logical)

```
Vault
├── metadata
│   ├── version
│   ├── kdf_params
│   └── created_at
├── entries
│   ├── entry_id
│   │   ├── site
│   │   ├── username
│   │   ├── encrypted_password
│   │   ├── iv
│   │   └── auth_tag
```

### Storage Options

- Local encrypted file
- OS secure storage (Keychain / DPAPI)
- Encrypted database (SQLCipher)

### Security Notes

- Entire vault encrypted
- Tamper detection
- File permissions locked

---

## 5⃣ Password Vault Manager

### Responsibility

- CRUD operations on credentials

### Operations

- Add password
- Retrieve password
- Update password
- Delete password
- Search entries

### Flow (Retrieve)

1. Authenticate user
2. Load encrypted entry
3. Decrypt in memory
4. Auto-clear after use

### Security Notes

- No clipboard persistence
- Optional auto-expire paste
- No plaintext caching

---

## 6⃣ Session Manager

### Responsibility

- Control access lifecycle

### Features

- Session timeout
- Inactivity logout
- Manual lock

### Behavior

- Key material destroyed on logout
- Re-authentication required

---

## 7⃣ Audit & Monitoring (Optional)

### Responsibility

- Detect suspicious behavior

### Tracks

- Failed login attempts
- Vault access patterns
- Timestamped operations

### Security Notes

- Logs never include secrets
- Logs are append-only

---

## 🔄 End-to-End Flow (Store Password)

1. User unlocks vault
2. Master password → Key derivation
3. Password encrypted using AES-GCM
4. Encrypted blob stored
5. Keys remain in volatile memory

---

## 🔄 End-to-End Flow (Retrieve Password)

1. User authenticated
2. Encrypted password fetched
3. Decrypted in memory
4. Display briefly / copy securely
5. Memory wiped immediately

---

## 🚨 Threat Model & Mitigations

| Threat           | Mitigation        |
| ---------------- | ----------------- |
| Database breach  | Strong encryption |
| Brute force      | Argon2 + lockouts |
| Memory dump      | Short-lived keys  |
| Replay attack    | Nonce + AEAD      |
| Tampering        | Auth tags         |
| Shoulder surfing | Masked UI         |

---

## 🔐 Best Practices Summary

✔ Zero-knowledge design
✔ No plaintext persistence
✔ Authenticated encryption
✔ Strong KDF with salt
✔ Memory hygiene
✔ Secure defaults

---

## 📌 Extensions (Optional)

- Hardware security module (TPM)
- Biometric unlock (OS-level)
- Password strength analysis
- Secure password sharing
- Multi-device sync with end-to-end encryption
