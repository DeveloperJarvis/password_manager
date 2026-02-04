# Password Manager Threat Model

This document outlines potential threats, mitigations, and security assumptions for the Password Manager.

---

## 1. Threat Categories

### 1.1 External Attackers

- Try to steal vault files or intercept passwords.
- Mitigation:
  - Vault encrypted with AES-256-GCM
  - KDF with high iteration counts
  - Vault integrity verification on every load

### 1.2 Insider Threats

- Malicious users or administrators accessing vaults.
- Mitigation:
  - Vault encryption key derived from user master password (not stored anywhere)
  - Audit logging for sensitive operations

### 1.3 Brute Force & Dictionary Attacks

- Repeated password guesses.
- Mitigation:
  - Lockout after configurable failed attempts
  - Delay or exponential backoff between retries
  - Strong KDF (PBKDF2 / Argon2id)

### 1.4 Tampering

- Modifying encrypted vault or metadata.
- Mitigation:
  - Authenticated encryption (AES-GCM)
  - Optional HMAC for metadata
  - Integrity check raises exceptions on tamper

### 1.5 Memory Scraping

- Sensitive data left in RAM.
- Mitigation:
  - Zero-out sensitive variables after use
  - Avoid storing passwords in logs

---

## 2. Security Assumptions

1. Users choose **strong, unique master passwords**.
2. Vault files are stored in a **trusted filesystem**.
3. No trusted enclave is assumed (plain memory is used for active vault operations).
4. Python runtime is **trusted and not compromised**.

---

## 3. Mitigation Summary

| Threat              | Mitigation                                  |
| ------------------- | ------------------------------------------- |
| Vault theft         | AES-256-GCM encryption with master key      |
| Brute-force attacks | KDF with high iterations, lockout mechanism |
| Tampering           | Integrity verification (AES-GCM/HMAC)       |
| Memory scraping     | Clear sensitive data after use              |
| Insider access      | Master key never stored, audit logs         |

---

## 4. Recommendations

- Regular backups of encrypted vaults.
- Keep Python dependencies up-to-date.
- Audit logs can be monitored for abnormal access patterns.
- Consider hardware-backed key storage for high-security scenarios.

```

```
