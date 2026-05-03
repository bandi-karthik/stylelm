from typing import Optional


class UserManager:
    def __init__(self, save_file_name: str = "user_database.txt"):
        self.save_file_name = save_file_name
        self.active_tokens = {}
        open(self.save_file_name, "a").close()

    def _encode_field(self, value: Optional[str]) -> str:
        if value is None:
            return "None"
        return value.replace(" ", "$")

    def _decode_field(self, value: str) -> Optional[str]:
        decoded = value.replace("$", " ")
        return None if decoded == "None" else decoded

    def _read_users(self):
        with open(self.save_file_name, "r") as user_file:
            for line in user_file:
                parts = line.strip().split(" ")
                if len(parts) == 4:
                    yield parts

    def _write_user_record(
        self,
        username: str,
        password: str,
        email: Optional[str],
        address: Optional[str]
    ) -> None:
        record = " ".join([
            self._encode_field(username),
            self._encode_field(password),
            self._encode_field(email),
            self._encode_field(address),
        ])
        with open(self.save_file_name, "a") as user_file:
            user_file.write(record + "\n")

    def register(
        self,
        username: str,
        password: str,
        email: Optional[str] = None,
        address: Optional[str] = None
    ) -> None:
        for saved_username, *_ in self._read_users():
            if self._decode_field(saved_username) == username:
                raise ValueError(f"Username already exists: {username}")

        self._write_user_record(username, password, email, address)

    def get_user(self, username: str):
        for saved_username, saved_password, saved_email, saved_address in self._read_users():
            decoded_username = self._decode_field(saved_username)
            if decoded_username == username:
                return User(
                    decoded_username,
                    self._decode_field(saved_password),
                    self._decode_field(saved_email),
                    self._decode_field(saved_address),
                )
        return None
