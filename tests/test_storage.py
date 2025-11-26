import tempfile
from pathlib import Path

import pytest

from password_manager.storage import Storage


def test_storage_roundtrip_and_crud():
    with tempfile.TemporaryDirectory() as td:
        data = Path(td) / "data.enc"
        salt = Path(td) / "salt.bin"
        s = Storage(data, salt)
        s.initialize("masterpass")
        # empty store
        assert s.list_entries("masterpass") == {}
        s.add_entry("masterpass", "site", "user", "pass123", "note")
        entry = s.get_entry("masterpass", "site")
        assert entry["username"] == "user"
        assert entry["password"] == "pass123"
        s.delete_entry("masterpass", "site")
        assert s.list_entries("masterpass") == {}


def test_wrong_password_fails():
    with tempfile.TemporaryDirectory() as td:
        data = Path(td) / "data.enc"
        salt = Path(td) / "salt.bin"
        s = Storage(data, salt)
        s.initialize("masterpass")
        with pytest.raises(ValueError):
            s.list_entries("wrongpass")
