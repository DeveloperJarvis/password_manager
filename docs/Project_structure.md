# 📁 Password Manager – Project Structure

```
password_manager/
├── main.py
├── setup.py
├── README.md
├── LICENSE
├── SECURITY.md
│
├── auth/
│   ├── __init__.py
│   ├── authenticator.py        # Master password verification
│   ├── rate_limiter.py         # Brute-force protection
│
├── crypto/
│   ├── __init__.py
│   ├── key_derivation.py       # Argon2 / PBKDF2 logic
│   ├── encryption.py           # AES-GCM encrypt/decrypt
│   ├── integrity.py            # HMAC / auth tag validation
│   └── random.py               # CSPRNG utilities
│
├── key_management/
│   ├── __init__.py
│   ├── master_key.py           # Master key lifecycle
│   ├── key_store.py            # In-memory key handling
│   └── key_rotation.py         # Optional key re-derivation
│
├── vault/
│   ├── __init__.py
│   ├── vault_manager.py        # High-level vault operations
│   ├── entry.py                # Vault entry model
│   ├── search.py               # Secure metadata search
│
├── storage/
│   ├── __init__.py
│   ├── secure_file.py          # Encrypted file storage
│   ├── backend.py              # Storage abstraction
│   └── metadata.py             # Vault metadata & versioning
│
├── session/
│   ├── __init__.py
│   ├── session_manager.py      # Session lifecycle
│   ├── timeout.py              # Auto-lock & idle detection
│
├── observability/
│   ├── __init__.py
│   ├── audit_log.py            # Security event logging
│   └── metrics.py              # Non-sensitive metrics
│
├── utils/
│   ├── __init__.py
│   ├── memory.py               # Secure memory wipe helpers
│   ├── validation.py           # Input validation
│   └── constants.py            # Security constants
│
├── exceptions/
│   ├── __init__.py
│   ├── auth_errors.py
│   ├── crypto_errors.py
│   └── vault_errors.py
│
├── tests/
│   ├── __init__.py
│   ├── unit/
│   │   ├── test_auth.py
│   │   ├── test_crypto.py
│   │   ├── test_vault.py
│   │   └── test_storage.py
│   ├── integration/
│   │   └── test_full_flow.py
│   └── security/
│       ├── test_tamper_detection.py
│       └── test_bruteforce_protection.py
│
└── docs/
    ├── architecture.md
    ├── threat_model.md
    └── cryptography.md
```

---

## 🧠 Design Rationale (Why This Structure Works)

### 🔐 Security Isolation

- **Crypto logic is isolated** from storage and auth
- Keys never leak into persistence layers
- Clear trust boundaries

### 🧪 Testability

- Crypto, auth, and vault logic are independently testable
- Security-specific test suite included

### 🔁 Extensibility

- Swap storage backend (file → database → cloud)
- Plug in OS keychain or HSM later

### 📚 Audit-Friendly

- Easy to review cryptographic flow
- Clear responsibility per module

---

## 🧱 Responsibility Breakdown

| Layer          | Responsibility                       |
| -------------- | ------------------------------------ |
| auth           | Authentication & brute-force defense |
| crypto         | Encryption, decryption, KDF          |
| key_management | Key lifecycle & memory safety        |
| vault          | Business logic for secrets           |
| storage        | Persistence & versioning             |
| session        | Access control lifecycle             |
| observability  | Audit without leaking secrets        |
| utils          | Safe helpers                         |
| tests          | Validation & security assurance      |

---

## 🧩 Minimal Version (If You Want Simpler)

```
password_manager/
├── crypto/
├── vault/
├── storage/
├── auth/
├── tests/
└── main.py
```

Still secure — just fewer extension points.

---

## 🏁 Interview Tip

If asked _“Why so many folders?”_, the correct answer is:

> “To enforce security boundaries and prevent accidental key exposure.”

That’s a **green flag** answer.
