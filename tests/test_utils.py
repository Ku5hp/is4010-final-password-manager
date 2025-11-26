import pytest

from password_manager.utils import generate_password


def test_generate_password_length():
    p = generate_password(12)
    assert isinstance(p, str)
    assert len(p) == 12


def test_generate_password_symbols_control():
    p = generate_password(10, use_symbols=False)
    # ensure no punctuation characters
    import string
    assert not any(ch in string.punctuation for ch in p)


def test_generate_small_length_error():
    with pytest.raises(ValueError):
        generate_password(2)
