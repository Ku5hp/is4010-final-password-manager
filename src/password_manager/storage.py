"""Storage helpers: encrypt/decrypt JSON data using a master password."""
from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Dict, Optional

import base64
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend
from cryptography.fernet import Fernet, InvalidToken


class Storage:
    """Manage encrypted storage for credentials.

    Stores a single encrypted JSON blob at data_path and a salt at salt_path.
    """

    def __init__(self, data_path: Path, salt_path: Path):
        self.data_path = Path(data_path)
        self.salt_path = Path(salt_path)
        if not self.data_path.parent.exists():
            self.data_path.parent.mkdir(parents=True, exist_ok=True)

    @staticmethod
    def _derive_key(password: str, salt: bytes) -> bytes:
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=390000,
            backend=default_backend(),
        )
        return base64.urlsafe_b64encode(kdf.derive(password.encode()))

    def initialize(self, master_password: str) -> None:
        """Create new storage with empty data and write salt."""
        salt = os.urandom(16)
        key = self._derive_key(master_password, salt)
        f = Fernet(key)
        token = f.encrypt(json.dumps({}).encode())
        self.salt_path.write_bytes(salt)
        self.data_path.write_bytes(token)

    def load(self, master_password: str) -> Dict[str, Dict]:
        """Load and decrypt stored data. Raises ValueError on bad password or missing files."""
        if not self.salt_path.exists() or not self.data_path.exists():
            raise FileNotFoundError("storage not initialized; run init first")
        salt = self.salt_path.read_bytes()
        key = self._derive_key(master_password, salt)
        f = Fernet(key)
        try:
            raw = f.decrypt(self.data_path.read_bytes())
        except InvalidToken as exc:
            raise ValueError("invalid master password") from exc
        return json.loads(raw.decode())

    def save(self, master_password: str, data: Dict[str, Dict]) -> None:
        salt = None
        if self.salt_path.exists():
            salt = self.salt_path.read_bytes()
        else:
            salt = os.urandom(16)
            self.salt_path.write_bytes(salt)
        key = self._derive_key(master_password, salt)
        f = Fernet(key)
        token = f.encrypt(json.dumps(data).encode())
        self.data_path.write_bytes(token)

    # convenience operations
    def list_entries(self, master_password: str) -> Dict[str, Dict]:
        return self.load(master_password)

    def add_entry(self, master_password: str, name: str, username: str, password: str, notes: Optional[str] = None) -> None:
        data = self.load(master_password)
        data[name] = {"username": username, "password": password, "notes": notes}
        self.save(master_password, data)

    def get_entry(self, master_password: str, name: str) -> Dict:
        data = self.load(master_password)
        if name not in data:
            raise KeyError(f"entry '{name}' not found")
        return data[name]

    def delete_entry(self, master_password: str, name: str) -> None:
        data = self.load(master_password)
        if name in data:
            del data[name]
            self.save(master_password, data)
        else:
            raise KeyError(f"entry '{name}' not found")
