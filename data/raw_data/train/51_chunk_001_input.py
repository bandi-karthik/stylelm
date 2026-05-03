import os
import secrets
import time
from typing import Dict, Optional


USER_DATABASE_FILE = "user_database.txt"


def get_current_time() -> float:
    return time.time()


class Token:
    """Represents a login token with an expiration timestamp."""

    def __init__(self, expiry_duration: int = 3600 * 24):
        self.token = self._generate_token()
        self.expire_date = get_current_time() + expiry_duration

    def _generate_token(self) -> str:
        return secrets.token_hex(16)

    def is_expire(self) -> bool:
        return get_current_time() > self.expire_date


class User:
    """Stores user account information."""

    def __init__(
        self,
        username: str,
        password: str,
        email: Optional[str] = None,
        address: Optional[str] = None
    ):
        self.username = username
        self.password = password
        self.email = email
        self.address = address

    def update_profile(self, email: Optional[str] = None, address: Optional[str] = None) -> None:
        self.email = email
        self.address = address

    def get_profile(self) -> Dict[str, Optional[str]]:
        return {
            "username": self.username,
            "email": self.email,
            "address": self.address,
        }

    def check_password(self, password: str) -> bool:
        return self.password == password


class UserManager:
    def __init__(self, save_file_name: str = USER_DATABASE_FILE):
        self.save_file_name = save_file_name
        self.active_tokens = {}
        if not os.path.exists(self.save_file_name):
            open(self.save_file_name, "x").close()
