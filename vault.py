import base64
import json
import os
from pathlib import Path

from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

MAGIC = b"PMV1"

def derive_key(password: str, salt: bytes) -> bytes:
    kdf = Scrypt(salt=salt, length=32, n=2 ** 17, r=8, p=1)
    return base64.urlsafe_b64encode(kdf.derive(password.encode()))


class Vault:
    def __init__(self, path: Path):
        self.path = path
        self.salt = b""
        self.fernet = None
        self.entries = []

    def exists(self):
        return self.path.exists()

    def create(self, password: str):
        self.salt = os.urandom(16)
        self.fernet = Fernet(derive_key(password, self.salt))
        self.entries = []
        self.save()

    # def unlock(self, password: str):
    #     data = json.loads(self.path.read_text())
    #     salt = base64.b64decode(data["salt"])
    #     fernet = Fernet(derive_key(password, salt))
    #     try:
    #         plain = fernet.decrypt(data["vault"].encode())
    #     except InvalidToken:
    #         return False
    #     self.salt, self.fernet = salt, fernet
    #     self.entries = json.loads(plain)
    #     return True
    #
    # def save(self) -> None:
    #     token = self.fernet.encrypt(json.dumps(self.entries).encode())
    #     data = {
    #         "salt": base64.b64encode(self.salt).decode(),
    #         "vault": token.decode(),
    #     }
    #     tmp = self.path.with_suffix(".tmp")
    #     tmp.write_text(json.dumps(data))
    #     tmp.replace(self.path)
    def unlock(self, password: str) -> bool:
        raw = self.path.read_bytes()
        if raw[:4] != MAGIC:
            raise ValueError("Not a vault file")
        salt, token = raw[4:20], raw[20:]
        fernet = Fernet(derive_key(password, salt))
        try:
            plain = fernet.decrypt(token)
        except InvalidToken:
            return False  # wrong master password
        self.salt, self.fernet = salt, fernet
        self.entries = json.loads(plain)
        return True

    def save(self) -> None:
        token = self.fernet.encrypt(json.dumps(self.entries).encode())
        tmp = self.path.with_suffix(".tmp")
        tmp.write_bytes(MAGIC + self.salt + token)
        tmp.replace(self.path)