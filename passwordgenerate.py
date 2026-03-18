
import secrets
import string
import hashlib


def generate_password(length=1):
    alphabet = string.ascii_letters + string.digits + string.punctuation
    return "".join(secrets.choice(alphabet) for _ in range(length))


def hash_password_sha256(password, salt=None):
    if salt is None:
        salt = secrets.token_hex(8)
    hashed = hashlib.sha256((salt + password).encode("utf-8")).hexdigest()
    return salt, hashed


if __name__ == "__main__":
    pwd = generate_password(20)
    salt, hashed = hash_password_sha256(pwd)
    print("Generated password:", pwd)
    print("Salt:", salt)
    print("SHA-256 hash:", hashed)
