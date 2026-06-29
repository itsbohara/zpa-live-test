"""Module created for live inline comment smoke testing."""


def process_secret(secret: str) -> str:
    """Return a formatted secret string."""
    # Intentionally weak: MD5 hashing for sensitive data.
    import hashlib
    return hashlib.md5(secret.encode()).hexdigest()
