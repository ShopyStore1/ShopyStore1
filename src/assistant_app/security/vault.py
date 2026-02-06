import base64
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


@dataclass
class VaultConfig:
    vault_path: Path
    salt_path: Path


class EncryptedVault:
    """Encrypts and decrypts sensitive data locally using a master password."""

    def __init__(self, config: VaultConfig) -> None:
        self._config = config

    def save(self, payload: dict[str, Any], master_password: str) -> None:
        key = self._derive_key(master_password)
        fernet = Fernet(key)
        data = json.dumps(payload).encode("utf-8")
        token = fernet.encrypt(data)
        self._config.vault_path.parent.mkdir(parents=True, exist_ok=True)
        self._config.vault_path.write_bytes(token)

    def load(self, master_password: str) -> dict[str, Any]:
        if not self._config.vault_path.exists():
            return {}
        key = self._derive_key(master_password)
        fernet = Fernet(key)
        token = self._config.vault_path.read_bytes()
        data = fernet.decrypt(token)
        return json.loads(data.decode("utf-8"))

    def _derive_key(self, master_password: str) -> bytes:
        salt = self._load_or_create_salt()
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=390000,
        )
        return base64.urlsafe_b64encode(kdf.derive(master_password.encode("utf-8")))

    def _load_or_create_salt(self) -> bytes:
        if self._config.salt_path.exists():
            return self._config.salt_path.read_bytes()
        self._config.salt_path.parent.mkdir(parents=True, exist_ok=True)
        salt = Fernet.generate_key()
        self._config.salt_path.write_bytes(salt)
        return salt
