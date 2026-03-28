"""Password hashing and verification (stdlib only)."""

from __future__ import annotations

import hashlib
import secrets


def hash_password(plain: str) -> tuple[str, str]:
    salt = secrets.token_hex(16)
    dk = hashlib.pbkdf2_hmac(
        "sha256", plain.encode("utf-8"), salt.encode("ascii"), 120_000
    )
    return salt, dk.hex()


def verify_password(plain: str, salt: str, password_hash: str) -> bool:
    dk = hashlib.pbkdf2_hmac(
        "sha256", plain.encode("utf-8"), salt.encode("ascii"), 120_000
    )
    return secrets.compare_digest(dk.hex(), password_hash)
