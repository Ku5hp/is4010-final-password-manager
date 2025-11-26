"""Utility functions for password manager."""
import secrets
import string


def generate_password(length: int = 16, use_symbols: bool = True) -> str:
    """Generate a secure password.

    Args:
        length: total length of password
        use_symbols: include punctuation characters

    Returns:
        A generated password string.
    """
    if length < 4:
        raise ValueError("length must be at least 4")

    alphabet = string.ascii_letters + string.digits
    if use_symbols:
        alphabet += string.punctuation

    # ensure at least one lowercase, uppercase, digit
    password = [secrets.choice(string.ascii_lowercase),
                secrets.choice(string.ascii_uppercase),
                secrets.choice(string.digits)]
    if use_symbols:
        password.append(secrets.choice(string.punctuation))

    while len(password) < length:
        password.append(secrets.choice(alphabet))

    secrets.SystemRandom().shuffle(password)
    return ''.join(password)
